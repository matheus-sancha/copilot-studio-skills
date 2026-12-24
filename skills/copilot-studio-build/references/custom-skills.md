# Custom skills

A custom skill carries one procedure or body of reference the agent applies on demand: producing a document, following a checklist, reading a file format. The agent sees only its `name` and `description` until the description matches a request; then it reads the whole `SKILL.md`.

## The contract

Copilot Studio skips a skill that breaks these rules, with no error. Every skill you write or package meets all of them.

- **One skill, one upload.** A skill that is only a `SKILL.md` goes as a bare `<name>.md`. A skill with reference files or scripts goes as `<name>.zip`, with `SKILL.md` at the root of the archive (not inside a folder) and `/` in every path.
- **Frontmatter** opens the file between two `---` lines, with:
  - `name`: lowercase letters, numbers and single hyphens, at most 64 characters, not starting or ending with a hyphen. It must differ from every other skill in the agent, including `copilot-studio-router`, `copilot-studio-plan`, `copilot-studio-build` and `copilot-studio-evaluate`.
  - `description`: one line, at most 1,024 characters. Put it in double quotes if it holds a colon.
- **Encoding:** UTF-8 without a byte-order mark.
- **Size:** `SKILL.md` under 500 lines and under 20,000 characters. Whether a longer one uploads and is followed is "check in your tenant"; staying under is the safe side.
- **Folders:** `references/` one level deep; no folder more than three deep; at most 350 files and 50 MB per package.

## Write a new skill

Take everything from the plan's row in **4. Custom skills** and from what the rest of the plan says about the task: the job in **2. Purpose**, the rules in **3. Instructions**, the split in **11**. Use the name the plan gives.

### The description

The description decides when the skill fires, so it carries the triggers, not the steps:

```
description: "Writes the DE/PARA sheet for a tubing assembly: one row per port, from and to. Use when the user asks for a DE/PARA, a from-to list, or the connections of an instrumentation group."
```

- Start with what the skill does, in the words users will use.
- Then `Use when` and one trigger per distinct way it is reached.
- No two skills in the agent share a trigger: that makes the agent pick at random.

### The body

Write for the agent that will run it, as numbered steps it follows in order:

1. **What it needs first:** the inputs, and what to ask when one is missing.
2. **The steps,** each ending on a check the agent can make: "every port in the model has a row", not "make the list".
3. **The output:** its exact format: file type, sections or columns, what each cites. The harness creates Word, Excel, PowerPoint and PDF files by itself and offers them as downloads, 10 MB per file at most; describe the file's content, not code to write it.
4. **The rules** the plan sets for this task, each with its reason.

Put a long table, a template or a worked example in `references/<file>.md`, with a line in `SKILL.md` saying when to read it. That makes the skill a `.zip`.

### Scripts

Add a script only when the plan's row names one, or the task is exact computation the model gets wrong by hand (parsing a file format, sums over hundreds of rows).

What the sandbox offers was observed once, in one tenant, on 2026-09-20: Python 3.12 with `openpyxl`, `xlsxwriter`, `python-docx`, `python-pptx`, `reportlab`, `pypdf`, `Pillow`, `pandas`, `numpy`, `matplotlib`, `bs4`, `lxml`, `yaml` and `jinja2`; no network; nothing can be installed. Whether bundled scripts run, and with which packages, is "check in your tenant" (open question 4 of the plan skill). So:

- Use only the standard library and the packages above.
- Make the script print what it did, so the agent can tell the user.
- In `SKILL.md`, say what the agent does when the script fails: the manual method, or stop and say why.

### Check it

Before handing over, read the skill once as the agent would: does the description fire on the plan's requests for this task and on nothing else? Does every step end on a check? Does it hold every rule the plan gives for this task?

## Package

For a skill the maker supplies, and for any new skill that is a `.zip`:

1. Put the skill's files in a folder in the sandbox, as the skill lays them out. For a supplied `.zip`, use it as it is.
2. Run the packager bundled with this skill, naming the skills already in the agent (from section 4 and any the maker mentions):

   ```
   python3 scripts/package_skill.py <folder or zip> --out <output folder> --taken <name> <name>
   ```

3. Read every line it prints:
   - `note:` a fix it made (a wrapper folder removed, a byte-order mark removed, the zip named after the skill) or a risk (a file type not on Microsoft's list). Tell the maker each one in a line.
   - `problem:` a rule broken; no zip was written. Fix what is mechanical and run it again. For any other problem, ask the maker, with the fixes as options.
   - `ok: <path>`: hand that zip over.

If the script can't run in this agent, check the same rules by reading the files, and hand over each file with the zip steps below.

Whether the agent can hand over a `.zip` as a download is "check in your tenant". If it can't, give each file separately and tell the maker:

> Put the files in one folder, keeping `references/` and `scripts/` as subfolders. Open the folder, select everything **inside** it (not the folder itself), right-click, and choose **Send to** > **Compressed (zipped) folder** (on a Mac: **Compress**). Rename the zip to `<name>.zip`. If the upload says SKILL.md is missing at the root, the zip holds the folder instead of its contents: zip again from inside the folder.

A skill downloaded back out of Copilot Studio comes back as its `SKILL.md` only, without its other files. The maker keeps the zip as the source.
