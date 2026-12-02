---
name: project-init
description: Initializes a project folder that the PM has already created under AKAM_Projects/ (e.g. /project-init My_Product_Scope --scope). The PM picks the project type with --scope (product scope document), --idea (idea brief) or --outcome (outcome proposal). Strictly verifies the folder name, records the type in <Project>/project.json, then creates the folder structure, the first context version (<Project>_context_v1.md), the lock files, the activity log, and the project brief. Never creates a project folder from a typo.
argument-hint: <Project> --scope|--idea|--outcome
---

# /project-init: Set Up a Project Folder

## Project types
| Flag | Type | Document written later by /project-scope | Template | Context template |
|---|---|---|---|---|
| `--scope` | Product scope | `scopes/<Project>_scope.md` | `templates/product-scope-template.md` | `context-template.md` |
| `--idea` | Idea brief | `scopes/<Project>_idea.md` | `templates/idea-template.md` | `context-template-idea.md` |
| `--outcome` | Outcome proposal | `scopes/<Project>_outcome.md` | `templates/outcome-proposal-template.md` | `context-template-outcome.md` |

The type is stored in `<Project>/project.json` and never changes after init. A project without `project.json` (created before types existed) is a **scope** project.

## Step 1: Strict folder verification (project-guard A1)
```bash
python3 .claude/pmkit/pm.py check <Project> --init
```
- The folder must **already exist**, its name must match **exactly, including case**, and it must follow the naming rules: letters, digits, `_` and `-`, no spaces, and not a reserved name.
- On failure: **STOP.** Show the errors and the `similar` suggestions, and ask the PM to re-run with the exact folder name. **Never create or rename a folder.**
- If `<Project>_context_v<N>.md` already exists, this is a **re-init**. Tell the PM the latest version and ask whether they want to (a) only repair missing folders and files, or (b) update the Snapshot, which creates a new version. Never overwrite an existing version.

## Step 1b: Project type
1. Parse the flag from the arguments: exactly one of `--scope`, `--idea`, `--outcome`. More than one flag: stop and ask for one.
2. `python3 .claude/pmkit/pm.py type <Project>` shows the current type and whether it is `declared` (project.json exists).
   - **New project (no context yet) and no flag:** ask the PM with AskUserQuestion: Product scope / Idea brief / Outcome proposal. Never pick a default silently.
   - **Re-init and no flag:** keep the existing type (a project with no project.json stays `scope`).
   - **Re-init and the flag differs from the existing type:** **STOP.** "`<Project>` is a <type> project. The type can't change after init." Don't change anything.
3. **Template check:** `templates/<template>` for the chosen type must exist. If `templates/outcome-proposal-template.md` (or `idea-template.md`) is missing, **STOP** and tell the PM to supply it (the outcome template must be converted from the PDF in `templates/` to Markdown in the same style as `product-scope-template.md`). Create nothing.

## Step 2: Confirm ⏸ (project-guard A3)
Show the confirmation block, including **Project type: <Scope | Idea Brief | Outcome Proposal>**. "This run will: record the type in project.json, create references/, value/, research/, scopes/, reports/, log/, `<Project>_context_v1.md`, lock files, the log, and the brief." Wait for **yes**.

## Step 3: Create the structure
```
<Project>/
├── project.json                 {"type": "scope|idea|outcome"} (written by pm.py set-type)
├── <Project>_context_v1.md      from .claude/skills/project-init/<context template of the type>
├── <Project>_brief.html         auto-generated landing page
├── references/  (+ sources.md, _research.lock.md)   ← PM drops reference files here
├── value/       (+ _value.lock.md)                   ← PM drops value docs (VCDs etc.) here
├── research/                    versioned research outputs
├── scopes/                      exactly ONE file: <Project>_<scope|idea|outcome>.md (written by /project-scope)
├── reports/                     interactive HTML reports
└── log/                         events.jsonl + <Project>_log.html
```
- Create any folders that are missing. Create an empty `references/sources.md` if there isn't one.
- Record the type first: `python3 .claude/pmkit/pm.py set-type <Project> <scope|idea|outcome>`.
- The lock files are created in Step 5, after context v1 exists (`pm.py plan` and the other project commands fail the project check until then): `python3 .claude/pmkit/pm.py plan <Project> references` and `... plan <Project> value` create the empty locks.

## Step 4: Context v1
1. Ask the PM, in one message, for the Snapshot fields they know. Use the rows of the chosen context template's §1 Snapshot:
   - **scope:** product name, one-line problem, target customer or persona, **document stage (Product Brief or EC)**, document status, target release, Aha epic, owner, PM, architect, EM, PgM, and constraints.
   - **idea / outcome:** ask for exactly the fields in the §1 Snapshot of `context-template-idea.md` / `context-template-outcome.md` (e.g. name, one-line problem or outcome, target customer, owner, stage, constraints).
2. Copy the type's context template (`context-template.md`, `context-template-idea.md` or `context-template-outcome.md`) to `<Project>/<Project>_context_v1.md`:
   - Line 1 becomes `# PROJECT CONTEXT: <Project>`, and the Snapshot **Project folder** field becomes `<Project>`.
   - The version line becomes `_Version: v1 · Created: <now> by /project-init · Based on: none · Research used: references –, market –, internet –_`.
   - Set the Snapshot **Project type** row (if the template has one) to the type.
   - Fill in the Snapshot fields the PM gave. Leave the rest blank. Every §4 block stays "No evidence yet."
   - §7 Change log: `- v1 (<date>): Project initialized.`
3. Re-run `pm.py check <Project>`. It must pass.

## Step 5: Log and build
First create the locks: `pm.py plan <Project> references` and `pm.py plan <Project> value`.
```bash
RUN=$(python3 .claude/pmkit/pm.py new-run init)
python3 .claude/pmkit/pm.py log <Project> --run "$RUN" --skill project-init --step guard --type guard --status ok --summary "Folder verified and confirmed by PM (type: <type>)"
python3 .claude/pmkit/pm.py log <Project> --run "$RUN" --skill project-init --step context --type version --status ok --summary "Created context v1" --file <Project>_context_v1.md
python3 .claude/pmkit/pm.py log <Project> --run "$RUN" --skill project-init --step structure --type init --status ok --summary "Created folders, lock files, log and brief" --detail "<n> reference files found (not read)"
```
Logging also builds `log/<Project>_log.html` and `<Project>_brief.html`.

## Step 6: Hand-off
Report the project type and what was created, and point the PM to `<Project>/<Project>_brief.html`. Next step: `/project-research <Project> --all`.
