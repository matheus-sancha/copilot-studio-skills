"""Tests for scripts/check_skills.py, run with: python3 -m unittest discover -s tests"""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import check_skills  # noqa: E402

GOOD = "---\nname: {name}\ndescription: Does one thing. Use when testing.\nlicense: MIT\n---\n\n# Body\n"


class Fixture(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root)

    def skill(self, name, text=None, folder="skills", encoding="utf-8"):
        d = self.root / folder / name
        d.mkdir(parents=True)
        (d / "SKILL.md").write_text(GOOD.format(name=name) if text is None else text, encoding=encoding, newline="\n")
        return d

    def errors(self):
        return check_skills.check_sources(self.root)


class SourceRules(Fixture):
    def test_good_skill_passes(self):
        self.skill("good-skill")
        self.assertEqual(self.errors(), [])

    def test_missing_skill_md_names_the_folder(self):
        (self.root / "skills" / "empty").mkdir(parents=True)
        [err] = self.errors()
        self.assertIn("skills/empty", err)
        self.assertIn("no SKILL.md", err)

    def test_bad_names(self):
        for bad in ["Upper-case", "-leading", "trailing-", "double--hyphen", "under_score", "a" * 65]:
            with self.subTest(bad=bad):
                self.setUp()
                self.skill(bad)
                errs = self.errors()
                self.assertTrue(any(f"skills/{bad}/SKILL.md" in e and "name" in e for e in errs), errs)

    def test_name_must_match_folder(self):
        self.skill("folder-name", GOOD.format(name="other-name"))
        [err] = self.errors()
        self.assertIn("skills/folder-name/SKILL.md", err)
        self.assertIn("does not match", err)

    def test_missing_or_empty_description(self):
        cases = {
            "missing": "---\nname: missing\n---\n",
            "empty": "---\nname: empty\ndescription: ''\n---\n",
        }
        for name, text in cases.items():
            self.skill(name, text)
        errs = self.errors()
        for name in cases:
            self.assertTrue(any(f"skills/{name}/SKILL.md" in e and "description" in e for e in errs), errs)

    def test_description_too_long(self):
        self.skill("long", "---\nname: long\ndescription: " + "x" * 1025 + "\n---\n")
        [err] = self.errors()
        self.assertIn("1024", err)

    def test_description_on_several_lines(self):
        self.skill("multi", "---\nname: multi\ndescription: |\n  line one\n  line two\n---\n")
        [err] = self.errors()
        self.assertIn("single line", err)

    def test_invalid_yaml(self):
        self.skill("colon", "---\nname: colon\ndescription: Does this: and that: too\n---\n")
        [err] = self.errors()
        self.assertIn("skills/colon/SKILL.md", err)
        self.assertIn("YAML", err)

    def test_no_frontmatter(self):
        self.skill("bare", "# Just a body\n")
        [err] = self.errors()
        self.assertIn("frontmatter", err)

    def test_bom(self):
        self.skill("bom", encoding="utf-8-sig")
        errs = self.errors()
        self.assertTrue(any("BOM" in e for e in errs), errs)

    def test_over_line_budget(self):
        self.skill("lines", GOOD.format(name="lines") + "x\n" * 500)
        [err] = self.errors()
        self.assertIn("skills/lines/SKILL.md", err)
        self.assertIn("lines", err)

    def test_line_budget_boundary(self):
        body = GOOD.format(name="edge")
        self.skill("edge", body + "x\n" * (499 - body.count("\n")))
        self.assertEqual(self.errors(), [])
        self.setUp()
        self.skill("edge", body + "x\n" * (500 - body.count("\n")))
        [err] = self.errors()
        self.assertIn("500 lines", err)

    def test_character_budget_boundary(self):
        body = GOOD.format(name="edge")
        self.skill("edge", body + "y" * (19999 - len(body)))
        self.assertEqual(self.errors(), [])
        self.setUp()
        self.skill("edge", body + "y" * (20000 - len(body)))
        [err] = self.errors()
        self.assertIn("20000 characters", err)

    def test_description_at_limit_passes(self):
        self.skill("max", "---\nname: max\ndescription: " + "x" * 1024 + "\n---\n")
        self.assertEqual(self.errors(), [])

    def test_over_character_budget(self):
        self.skill("chars", GOOD.format(name="chars") + ("y" * 99 + "\n") * 200)
        [err] = self.errors()
        self.assertIn("skills/chars/SKILL.md", err)
        self.assertIn("20000", err)

    def test_nested_references(self):
        d = self.skill("nested")
        (d / "references" / "deeper").mkdir(parents=True)
        (d / "references" / "deeper" / "note.md").write_text("x")
        [err] = self.errors()
        self.assertIn("skills/nested/references/deeper", err)

    def test_flat_references_pass(self):
        d = self.skill("flat")
        (d / "references").mkdir()
        (d / "references" / "note.md").write_text("x")
        self.assertEqual(self.errors(), [])

    def test_duplicate_name_across_folders(self):
        self.skill("same")
        self.skill("same", folder="diagnostics")
        errs = self.errors()
        self.assertTrue(any("same" in e and "more than once" in e for e in errs), errs)

    def test_diagnostics_are_checked(self):
        self.skill("Bad", folder="diagnostics")
        self.assertTrue(any("diagnostics/Bad/SKILL.md" in e for e in self.errors()))


class Assets(Fixture):
    def dist(self, *names):
        d = self.root / "dist"
        d.mkdir()
        for n in names:
            (d / n).write_text("x")
        return d

    def test_one_asset_per_skill_passes(self):
        self.skill("one")
        self.skill("two")
        self.assertEqual(check_skills.check_assets(self.root, self.dist("one.md", "two.zip")), [])

    def test_missing_asset(self):
        self.skill("one")
        self.skill("two")
        [err] = check_skills.check_assets(self.root, self.dist("one.md"))
        self.assertIn("two", err)
        self.assertIn("no release asset", err)

    def test_two_assets_for_one_skill(self):
        self.skill("one")
        [err] = check_skills.check_assets(self.root, self.dist("one.md", "one.zip"))
        self.assertIn("one", err)

    def test_diagnostics_are_not_released(self):
        self.skill("one")
        self.skill("probe", folder="diagnostics")
        self.assertEqual(check_skills.check_assets(self.root, self.dist("one.md")), [])
        self.setUp()
        self.skill("one")
        self.skill("probe", folder="diagnostics")
        [err] = check_skills.check_assets(self.root, self.dist("one.md", "probe.md"))
        self.assertIn("probe.md", err)

    def test_stray_asset(self):
        self.skill("one")
        [err] = check_skills.check_assets(self.root, self.dist("one.md", "ghost.zip"))
        self.assertIn("ghost.zip", err)


@unittest.skipUnless(shutil.which("pwsh"), "pwsh is not installed")
class EndToEnd(Fixture):
    def setUp(self):
        super().setUp()
        (self.root / "scripts").mkdir()
        shutil.copy(REPO / "scripts" / "build-release.ps1", self.root / "scripts")

    def run_check(self):
        return subprocess.run(
            [sys.executable, str(REPO / "scripts" / "check_skills.py"), "--root", str(self.root)],
            capture_output=True, text=True,
        )

    def test_real_build_passes(self):
        self.skill("plain")
        d = self.skill("bundled")
        (d / "references").mkdir()
        (d / "references" / "a.md").write_text("x")
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_build_leaves_diagnostics_out_unless_asked(self):
        self.skill("plain")
        self.skill("probe", folder="diagnostics")
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        dist = self.root / "out"
        build = [shutil.which("pwsh"), "-NoProfile", "-File", str(self.root / "scripts" / "build-release.ps1"),
                 "-OutputDir", str(dist), "-Verify"]
        subprocess.run(build, check=True, capture_output=True)
        self.assertEqual(sorted(p.name for p in dist.iterdir()), ["plain.md"])
        subprocess.run(build + ["-Diagnostics"], check=True, capture_output=True)
        self.assertEqual(sorted(p.name for p in dist.iterdir()), ["plain.md", "probe.md"])

    def test_failing_build_fails_the_check(self):
        # A skill whose name line the build can't read: the build throws.
        self.skill("odd", "---\nname: 'odd'\ndescription: Does one thing.\n---\n")
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("release build failed", result.stdout)


if __name__ == "__main__":
    unittest.main()
