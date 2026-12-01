---
name: project-init
description: Initializes a project folder that the PM has already created under AKAM_Projects/ (e.g. /project-init DDoS_Mitigation_Outcome). Strictly verifies the folder name, then creates the folder structure, the first context version (<Project>_context_v1.md), the lock files, the activity log, and the project brief. Never creates a project folder from a typo.
argument-hint: <Project>
---

# /project-init: Set Up a Project Folder

## Step 1: Strict folder verification (project-guard A1)
```bash
python3 .claude/pmkit/pm.py check <Project> --init
```
- The folder must **already exist**, its name must match **exactly, including case**, and it must follow the naming rules: letters, digits, `_` and `-`, no spaces, and not a reserved name.
- On failure: **STOP.** Show the errors and the `similar` suggestions, and ask the PM to re-run with the exact folder name. **Never create or rename a folder.**
- If `<Project>_context_v<N>.md` already exists, this is a **re-init**. Tell the PM the latest version and ask whether they want to (a) only repair missing folders and files, or (b) update the Snapshot, which creates a new version. Never overwrite an existing version.

## Step 2: Confirm ⏸ (project-guard A3)
Show the confirmation block. "This run will: create references/, value/, research/, scopes/, reports/, log/, `<Project>_context_v1.md`, lock files, the log, and the brief." Wait for **yes**.

## Step 3: Create the structure
```
<Project>/
├── <Project>_context_v1.md      from .claude/skills/project-init/context-template.md
├── <Project>_brief.html         auto-generated landing page
├── references/  (+ sources.md, _research.lock.md)   ← PM drops reference files here
├── value/       (+ _value.lock.md)                   ← PM drops value docs (VCDs etc.) here
├── research/                    versioned research outputs
├── scopes/                      exactly ONE file: <Project>_scope.md (written by /project-scope)
├── reports/                     interactive HTML reports
└── log/                         events.jsonl + <Project>_log.html
```
- Create any folders that are missing. Create an empty `references/sources.md` if there isn't one.
- Create the lock files: `python3 .claude/pmkit/pm.py plan <Project> references` and `... plan <Project> value`. These create the empty locks.

## Step 4: Context v1
1. Ask the PM, in one message, for the Snapshot fields they know: product name, one-line problem, target customer or persona, **document stage (Product Brief or EC)**, document status, target release, Aha epic, owner, PM, architect, EM, PgM, and constraints.
2. Copy `context-template.md` to `<Project>/<Project>_context_v1.md`:
   - Line 1 becomes `# PROJECT CONTEXT: <Project>`, and the Snapshot **Project folder** field becomes `<Project>`.
   - The version line becomes `_Version: v1 · Created: <now> by /project-init · Based on: none · Research used: references –, market –, internet –_`.
   - Fill in the Snapshot fields the PM gave. Leave the rest blank. Every §4 block stays "No evidence yet."
   - §7 Change log: `- v1 (<date>): Project initialized.`
3. Re-run `pm.py check <Project>`. It must pass.

## Step 5: Log and build
```bash
RUN=$(python3 .claude/pmkit/pm.py new-run init)
python3 .claude/pmkit/pm.py log <Project> --run "$RUN" --skill project-init --step guard --type guard --status ok --summary "Folder verified and confirmed by PM"
python3 .claude/pmkit/pm.py log <Project> --run "$RUN" --skill project-init --step context --type version --status ok --summary "Created context v1" --file <Project>_context_v1.md
python3 .claude/pmkit/pm.py log <Project> --run "$RUN" --skill project-init --step structure --type init --status ok --summary "Created folders, lock files, log and brief" --detail "<n> reference files found (not read)"
```
Logging also builds `log/<Project>_log.html` and `<Project>_brief.html`.

## Step 6: Hand-off
Report what was created and point the PM to `<Project>/<Project>_brief.html`. Next step: `/project-research <Project> --all`.
