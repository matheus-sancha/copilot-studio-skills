"""Check one skill against the Copilot Studio skill contract and zip it for upload.

    python3 package_skill.py SOURCE [--out DIR] [--taken NAME ...]

SOURCE is a skill folder, or a .zip of one. A zip whose files sit inside one
wrapper folder is unwrapped, because Copilot Studio wants SKILL.md at the
archive root. --taken names skills already in the agent; the four build skills
are always taken.

Prints "problem: ..." for each rule broken (no zip is written), "note: ..."
for each change made or risk found, and "ok: <path>" for the zip written.
Exit code 1 on any problem. Standard library only: PyYAML is used when present.
"""

import argparse
import re
import sys
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

BUILD_SKILLS = ("copilot-studio-router", "copilot-studio-plan", "copilot-studio-build", "copilot-studio-evaluate")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
NAME_MAX = 64
DESCRIPTION_MAX = 1024
COMPATIBILITY_MAX = 500
CHARS_MAX = 20000
LINES_MAX = 500
DEPTH_MAX = 3
FILES_MAX = 350
FILE_BYTES_MAX = 25 * 1024 * 1024
PACKAGE_BYTES_MAX = 50 * 1024 * 1024
SUPPORTED = {
    ".json", ".xml", ".yaml", ".yml", ".ini", ".config", ".utf8", ".docx", ".doc", ".docm",
    ".pdf", ".txt", ".rtf", ".md", ".ppt", ".pptx", ".ppsm", ".xlsx", ".xls", ".xlsm", ".csv",
    ".tsv", ".html", ".htm", ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".log",
    ".py", ".js", ".mjs", ".cjs", ".ts", ".mts", ".sh", ".bash",
}
JUNK_PARTS = {"__pycache__", ".git", "__MACOSX", ".ipynb_checkpoints"}
JUNK_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini"}


def is_junk(rel):
    parts = PurePosixPath(rel).parts
    return any(p in JUNK_PARTS for p in parts) or parts[-1] in JUNK_NAMES or rel.endswith(".pyc")


def collect(source):
    """Return {posix path in package: bytes} for the skill, unwrapping one wrapper folder."""
    files = {}
    if source.is_dir():
        for path in sorted(source.rglob("*")):
            if path.is_file():
                files[path.relative_to(source).as_posix()] = path.read_bytes()
    elif zipfile.is_zipfile(source):
        with zipfile.ZipFile(source) as archive:
            for info in archive.infolist():
                if not info.is_dir():
                    files[info.filename.replace("\\", "/").lstrip("/")] = archive.read(info)
    else:
        raise ValueError(f"{source}: not a folder or a .zip")
    files = {k: v for k, v in files.items() if not is_junk(k)}
    notes = []
    if "SKILL.md" not in files:
        tops = {PurePosixPath(k).parts[0] for k in files}
        if len(tops) == 1 and f"{next(iter(tops))}/SKILL.md" in files:
            top = next(iter(tops))
            files = {k[len(top) + 1:]: v for k, v in files.items()}
            notes.append(f"unwrapped the '{top}/' folder: SKILL.md must sit at the archive root")
    return files, notes


def frontmatter(text):
    lines = text.split("\n")
    if lines[0].rstrip("\r") != "---":
        raise ValueError("SKILL.md must start with a '---' line opening the YAML frontmatter")
    for end, line in enumerate(lines[1:], start=1):
        if line.rstrip("\r") == "---":
            break
    else:
        raise ValueError("the frontmatter has no closing '---' line")
    block = "\n".join(lines[1:end])
    try:
        import yaml
    except ImportError:
        return simple_yaml(block)
    try:
        data = yaml.safe_load(block)
    except yaml.YAMLError as e:
        raise ValueError(f"invalid YAML frontmatter ({str(e).splitlines()[0]}); quote a value that holds a colon")
    if not isinstance(data, dict):
        raise ValueError("the frontmatter is not a YAML mapping")
    return data


def simple_yaml(block):
    """Top-level 'key: value' lines only; enough for name and description."""
    data = {}
    for line in block.splitlines():
        if not line.strip() or line[0] in " \t#":
            continue
        key, sep, value = line.partition(":")
        if not sep:
            raise ValueError(f"invalid YAML frontmatter line '{line}'")
        value = value.strip()
        if value[:1] in ("'", '"') and value[-1:] == value[:1]:
            value = value[1:-1]
        elif ": " in value:
            raise ValueError(f"invalid YAML frontmatter: the value of '{key}' holds a colon; quote it")
        data[key.strip()] = value
    return data


def check(files, taken):
    problems, notes = [], []
    raw = files.get("SKILL.md")
    if raw is None:
        return None, ["no SKILL.md at the root of the skill"], notes
    if raw.startswith(b"\xef\xbb\xbf"):
        raw = raw[3:]
        files["SKILL.md"] = raw
        notes.append("removed the UTF-8 byte-order mark from SKILL.md")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return None, ["SKILL.md is not UTF-8"], notes

    lines = text.count("\n") + (0 if text.endswith("\n") else 1)
    if lines >= LINES_MAX:
        problems.append(f"SKILL.md has {lines} lines; keep it under {LINES_MAX} and move detail into references/")
    if len(text) >= CHARS_MAX:
        problems.append(f"SKILL.md has {len(text)} characters; keep it under {CHARS_MAX} and move detail into references/")

    try:
        meta = frontmatter(text)
    except ValueError as e:
        return None, problems + [str(e)], notes

    name = meta.get("name")
    if not isinstance(name, str) or not name:
        problems.append("name is missing or empty")
        name = None
    else:
        if len(name) > NAME_MAX:
            problems.append(f"name is {len(name)} characters, over {NAME_MAX}")
        if not NAME_RE.match(name):
            problems.append(f"name '{name}' must be lowercase letters, numbers and single hyphens, not starting or ending with one")
        if name in taken:
            problems.append(f"name '{name}' is already used by another skill in the agent")

    description = meta.get("description")
    if not isinstance(description, str) or not description.strip():
        problems.append("description is missing or empty")
    else:
        if len(description) > DESCRIPTION_MAX:
            problems.append(f"description is {len(description)} characters, over {DESCRIPTION_MAX}")
        if "\n" in description.strip():
            problems.append("description must be a single line")
    compatibility = meta.get("compatibility")
    if isinstance(compatibility, str) and len(compatibility) > COMPATIBILITY_MAX:
        problems.append(f"compatibility is {len(compatibility)} characters, over {COMPATIBILITY_MAX}")

    total = 0
    for rel, data in files.items():
        parts = PurePosixPath(rel).parts
        total += len(data)
        if parts[0] == "references" and len(parts) > 2:
            problems.append(f"{rel}: references/ must be one level deep, with no folders inside")
        if len(parts) - 1 > DEPTH_MAX:
            problems.append(f"{rel}: folders nest {len(parts) - 1} deep; keep it to {DEPTH_MAX}")
        if len(data) > FILE_BYTES_MAX:
            problems.append(f"{rel}: over 25 MB")
        suffix = PurePosixPath(rel).suffix.lower()
        if suffix not in SUPPORTED:
            notes.append(f"{rel}: '{suffix or 'no extension'}' is not on Microsoft's list of skill file types; check in your tenant that it installs")
    if len(files) > FILES_MAX:
        problems.append(f"{len(files)} files, over {FILES_MAX}")
    if total > PACKAGE_BYTES_MAX:
        problems.append("the files come to over 50 MB")
    return name, problems, notes


def write_zip(files, path):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        for rel in sorted(files, key=lambda r: (r != "SKILL.md", r)):
            archive.writestr(rel, files[rel])
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        if archive.testzip() is not None or "SKILL.md" not in names or any("\\" in n for n in names):
            raise RuntimeError(f"{path}: the zip did not read back cleanly")


def package(source, out, taken=()):
    """Return (zip path or None, problems, notes)."""
    files, notes = collect(Path(source))
    name, problems, more = check(files, set(BUILD_SKILLS) | set(taken))
    notes += more
    if problems or name is None:
        return None, problems, notes
    folder = Path(source).stem if Path(source).is_file() else Path(source).name
    if folder != name:
        notes.append(f"the package is named '{name}.zip' after the skill's name, not '{folder}'")
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{name}.zip"
    write_zip(files, path)
    return path, problems, notes


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("source", type=Path)
    parser.add_argument("--out", type=Path, default=Path.cwd())
    parser.add_argument("--taken", nargs="*", default=[], help="names of skills already in the agent")
    args = parser.parse_args(argv)
    try:
        path, problems, notes = package(args.source, args.out, args.taken)
    except (ValueError, OSError, zipfile.BadZipFile) as e:
        print(f"problem: {e}")
        return 1
    for note in notes:
        print(f"note: {note}")
    for problem in problems:
        print(f"problem: {problem}")
    if path:
        print(f"ok: {path}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
