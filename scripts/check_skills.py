"""Repo check: every skill meets the Copilot Studio skill contract, and the
release build makes one upload per skill in skills/.

The rules come from docs/research/copilot-studio-skill-contract.md. Copilot
Studio skips a skill that breaks them with no error, so this check is the only
place they are caught before a maker uploads the skill.

    python3 scripts/check_skills.py            # checks this repo
    python3 scripts/check_skills.py --root DIR

Each failure is printed as "<path>: <what is wrong>". Exit code 1 on any.
Needs PyYAML, and pwsh for the release build.
"""

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

# Both folders are uploaded into an agent, so both meet the contract. Only
# skills/ is released; the build makes diagnostics/ only with -Diagnostics.
SOURCE_DIRS = ("skills", "diagnostics")
RELEASE_DIRS = ("skills",)

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
NAME_MAX = 64
DESCRIPTION_MAX = 1024
COMPATIBILITY_MAX = 500
# Size budget: the 20,000-character cap Microsoft publishes for skill
# instructions, and the spec's 500-line guidance. Both are "under".
CHARS_MAX = 20000
LINES_MAX = 500

ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")


def skill_dirs(root, sources=SOURCE_DIRS):
    for source in sources:
        base = root / source
        if base.is_dir():
            yield from sorted(p for p in base.iterdir() if p.is_dir())


def rel(root, path):
    return path.relative_to(root).as_posix()


def frontmatter(text):
    """Return the frontmatter mapping, or raise ValueError saying why not."""
    lines = text.split("\n")
    if lines[0].rstrip("\r") != "---":
        raise ValueError("no YAML frontmatter: the file must start with a '---' line")
    for i, line in enumerate(lines[1:], start=1):
        if line.rstrip("\r") == "---":
            break
    else:
        raise ValueError("frontmatter has no closing '---' line")
    try:
        data = yaml.safe_load("\n".join(lines[1:i]))
    except yaml.YAMLError as e:
        first = str(e).splitlines()[0]
        raise ValueError(f"invalid YAML frontmatter ({first}); quote a value that holds a colon")
    if not isinstance(data, dict):
        raise ValueError("frontmatter is not a YAML mapping")
    return data


def check_skill(root, folder):
    manifest = folder / "SKILL.md"
    where = rel(root, manifest)
    if not manifest.is_file():
        return [f"{rel(root, folder)}: no SKILL.md"]

    raw = manifest.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        return [f"{where}: starts with a UTF-8 BOM; save it as UTF-8 without one"]
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return [f"{where}: not UTF-8"]

    errors = []
    lines = text.count("\n") + (0 if text.endswith("\n") else 1)
    if lines >= LINES_MAX:
        errors.append(f"{where}: {lines} lines, over the budget of under {LINES_MAX}")
    if len(text) >= CHARS_MAX:
        errors.append(f"{where}: {len(text)} characters, over the budget of under {CHARS_MAX}")

    try:
        meta = frontmatter(text)
    except ValueError as e:
        return errors + [f"{where}: {e}"]

    name = meta.get("name")
    if not isinstance(name, str) or not name:
        errors.append(f"{where}: name is missing or empty")
    else:
        if len(name) > NAME_MAX:
            errors.append(f"{where}: name is {len(name)} characters, over {NAME_MAX}")
        if not NAME_RE.match(name):
            errors.append(
                f"{where}: name '{name}' must be lowercase letters, numbers and single hyphens, "
                "not starting or ending with a hyphen"
            )
        if name != folder.name:
            errors.append(f"{where}: name '{name}' does not match its folder '{folder.name}'")

    description = meta.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append(f"{where}: description is missing or empty")
    else:
        if len(description) > DESCRIPTION_MAX:
            errors.append(f"{where}: description is {len(description)} characters, over {DESCRIPTION_MAX}")
        if "\n" in description.strip():
            errors.append(f"{where}: description must be a single line")

    compatibility = meta.get("compatibility")
    if isinstance(compatibility, str) and len(compatibility) > COMPATIBILITY_MAX:
        errors.append(f"{where}: compatibility is {len(compatibility)} characters, over {COMPATIBILITY_MAX}")

    references = folder / "references"
    if references.is_dir():
        for nested in sorted(p for p in references.iterdir() if p.is_dir()):
            errors.append(f"{rel(root, nested)}: references/ must be one level deep, with no folders inside")

    return errors


def check_sources(root):
    errors = []
    seen = {}
    for folder in skill_dirs(root):
        errors += check_skill(root, folder)
        seen.setdefault(folder.name, []).append(rel(root, folder))
    for name, places in seen.items():
        if len(places) > 1:
            errors.append(f"{', '.join(places)}: skill name '{name}' is used more than once")
    return errors


def check_assets(root, dist):
    """One <name>.md or <name>.zip per released skill, and nothing else."""
    expected = {folder.name for folder in skill_dirs(root, RELEASE_DIRS)}
    assets = sorted(p.name for p in dist.iterdir() if p.is_file())
    errors = []
    for name in sorted(expected):
        mine = [a for a in assets if a in (f"{name}.md", f"{name}.zip")]
        if not mine:
            errors.append(f"{name}: no release asset in the build output")
        elif len(mine) > 1:
            errors.append(f"{name}: more than one release asset ({', '.join(mine)})")
    for asset in assets:
        stem, dot, ext = asset.rpartition(".")
        if stem not in expected or ext not in ("md", "zip"):
            errors.append(f"{asset}: release asset that matches no skill")
    return errors


def check_build(root):
    pwsh = shutil.which("pwsh")
    if not pwsh:
        return ["scripts/build-release.ps1: release build failed: pwsh is not installed"]
    with tempfile.TemporaryDirectory() as out:
        dist = Path(out) / "dist"
        result = subprocess.run(
            [pwsh, "-NoProfile", "-File", str(root / "scripts" / "build-release.ps1"),
             "-OutputDir", str(dist), "-Verify"],
            capture_output=True, text=True,
        )
        if result.returncode != 0:
            # pwsh prints the throwing line, then the message last.
            output = ANSI_RE.sub("", result.stderr.strip() or result.stdout.strip())
            detail = [line for line in output.splitlines() if line.strip(" |")]
            message = detail[-1].lstrip("| ").strip() if detail else f"exit code {result.returncode}"
            return [f"scripts/build-release.ps1: release build failed: {message}"]
        return check_assets(root, dist)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args(argv)
    root = args.root.resolve()

    errors = check_sources(root) + check_build(root)
    for error in errors:
        print(error)
    count = sum(1 for _ in skill_dirs(root))
    print(f"{'FAIL' if errors else 'ok'}: {count} skills checked, {len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
