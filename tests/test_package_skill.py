"""Tests for the build skill's packager, run with: python3 -m unittest discover -s tests"""

import shutil
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
# No __pycache__ inside the skill folder: the release build would ship it.
sys.dont_write_bytecode = True
sys.path.insert(0, str(REPO / "skills" / "copilot-studio-build" / "scripts"))

import package_skill  # noqa: E402

sys.path.insert(0, str(REPO / "scripts"))
import check_skills  # noqa: E402

GOOD = "---\nname: {name}\ndescription: Reads one file type. Use when testing.\n---\n\n# Body\n"


class Packager(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.out = self.tmp / "out"

    def folder(self, name="tube-reader", text=None, extra=()):
        d = self.tmp / "src" / name
        d.mkdir(parents=True)
        (d / "SKILL.md").write_bytes((GOOD.format(name=name) if text is None else text).encode("utf-8"))
        for rel in extra:
            p = d / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("x")
        return d

    def zipped(self, files, name="supplied.zip"):
        path = self.tmp / name
        with zipfile.ZipFile(path, "w") as archive:
            for rel, data in files.items():
                archive.writestr(rel, data)
        return path

    def names(self, path):
        with zipfile.ZipFile(path) as archive:
            return archive.namelist()

    def test_folder_becomes_zip_with_skill_md_at_root(self):
        src = self.folder(extra=["references/format.md", "scripts/read.py", "__pycache__/read.cpython-312.pyc"])
        path, problems, _ = package_skill.package(src, self.out)
        self.assertEqual(problems, [])
        self.assertEqual(path.name, "tube-reader.zip")
        self.assertEqual(self.names(path), ["SKILL.md", "references/format.md", "scripts/read.py"])

    def test_wrapper_folder_and_backslashes_are_fixed(self):
        src = self.zipped({"tube-reader/SKILL.md": GOOD.format(name="tube-reader"), "tube-reader\\references\\a.md": "x"})
        path, problems, notes = package_skill.package(src, self.out)
        self.assertEqual(problems, [])
        self.assertEqual(self.names(path), ["SKILL.md", "references/a.md"])
        self.assertTrue(any("unwrapped" in n for n in notes))

    def test_bom_is_removed(self):
        src = self.folder()
        (src / "SKILL.md").write_bytes(b"\xef\xbb\xbf" + GOOD.format(name="tube-reader").encode())
        path, problems, notes = package_skill.package(src, self.out)
        self.assertEqual(problems, [])
        with zipfile.ZipFile(path) as archive:
            self.assertFalse(archive.read("SKILL.md").startswith(b"\xef\xbb\xbf"))
        self.assertTrue(any("byte-order mark" in n for n in notes))

    def test_zip_is_named_after_the_skill_not_the_folder(self):
        src = self.folder(name="downloads", text=GOOD.format(name="tube-reader"))
        path, problems, notes = package_skill.package(src, self.out)
        self.assertEqual((path.name, problems), ("tube-reader.zip", []))
        self.assertTrue(any("named 'tube-reader.zip'" in n for n in notes))

    def assertProblem(self, src, fragment, taken=()):
        path, problems, _ = package_skill.package(src, self.out, taken)
        self.assertIsNone(path)
        self.assertTrue(any(fragment in p for p in problems), problems)
        self.assertFalse(self.out.exists() and any(self.out.iterdir()))

    def test_bad_name(self):
        self.assertProblem(self.folder(text=GOOD.format(name="Tube_Reader")), "lowercase")

    def test_name_taken_by_a_build_skill_or_another_skill(self):
        self.assertProblem(self.folder(name="copilot-studio-plan"), "already used")
        shutil.rmtree(self.tmp / "src")
        self.assertProblem(self.folder(), "already used", taken=["tube-reader"])

    def test_multi_line_description(self):
        text = "---\nname: tube-reader\ndescription: |\n  Line one.\n  Line two.\n---\n"
        self.assertProblem(self.folder(text=text), "single line")

    def test_unquoted_colon(self):
        text = "---\nname: tube-reader\ndescription: Reads: tubes\n---\n"
        self.assertProblem(self.folder(text=text), "colon")

    def test_nested_references(self):
        self.assertProblem(self.folder(extra=["references/deep/a.md"]), "one level deep")

    def test_over_the_line_budget(self):
        text = GOOD.format(name="tube-reader") + "line\n" * 500
        self.assertProblem(self.folder(text=text), "lines")

    def test_no_skill_md(self):
        self.assertProblem(self.zipped({"notes/readme.md": "x"}), "no SKILL.md")

    def test_unknown_file_type_is_a_note_not_a_problem(self):
        path, problems, notes = package_skill.package(self.folder(extra=["assets/model.stp"]), self.out)
        self.assertEqual(problems, [])
        self.assertTrue(any(".stp" in n for n in notes))

    def test_over_the_character_budget(self):
        text = GOOD.format(name="tube-reader") + ("x" * 99 + "\n") * 200
        self.assertProblem(self.folder(text=text), "characters")

    def test_folders_nested_too_deep(self):
        self.assertProblem(self.folder(extra=["assets/a/b/c/model.png"]), "deep")

    def test_too_many_files(self):
        self.assertProblem(self.folder(extra=[f"references/r{i}.md" for i in range(350)]), "files, over")

    def test_rules_match_the_repo_check(self):
        for rule in ("NAME_MAX", "DESCRIPTION_MAX", "COMPATIBILITY_MAX", "CHARS_MAX", "LINES_MAX"):
            self.assertEqual(getattr(package_skill, rule), getattr(check_skills, rule), rule)
        self.assertEqual(package_skill.NAME_RE.pattern, check_skills.NAME_RE.pattern)


if __name__ == "__main__":
    unittest.main()
