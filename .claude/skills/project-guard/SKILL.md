---
name: project-guard
description: Mandatory safety check run first by every project command and agent. Strictly verifies the project folder name, checks that the latest versioned context file belongs to that folder, gets the PM's yes/no confirmation, and locks all reads and writes to that one folder. Prevents mixing context and sources across projects.
user-invocable: false
---

# Project Guard

**One run = one project.** Every output is written in the same folder where `/project-init` was run. Sources from different projects are never mixed.
**If any check fails: STOP.** Don't guess, auto-correct, or switch to a similar folder.

## Part A: Commands (main session)

### A1–A2. Strict check (always use the toolkit)
```bash
python3 .claude/pmkit/pm.py check <Project>          # /project-init uses: check <Project> --init
```
It returns JSON, and exit code 1 means stop. It checks:
- **Name rules:** letters, digits, `_` and `-` only, no spaces, and not a reserved folder (`templates`, `.claude`, `scopes`, `log`, `reports`).
- **Exact match:** the name must match an existing top-level folder exactly, including case. The check compares strings, because a plain path check on macOS ignores case.
- **references/** exists.
- **Project type** from `<Project>/project.json` (`scope`, `idea` or `outcome`; no file = `scope`). An invalid file fails the check. The result's `type` field tells every skill which template, guide and document file to use (`pm.py type <Project>`).
- **Latest context** `<Project>_context_v<N>.md` exists, its line 1 is `# PROJECT CONTEXT: <Project>`, and its Snapshot **Project folder** field equals `<Project>`.

On failure, show the errors and any `similar` names *as suggestions only*, then ask the PM to re-run the command with the correct name. If no name was given, list valid project folders (those with a context file) and ask. Never pick one yourself.

### A3. Confirmation gate ⏸ (every run)
Show this block and wait for an explicit **yes**. Use AskUserQuestion with Yes and No options if it's available.
```
Project check: please confirm
  Project folder : AKAM_Projects/<Project>/
  Context        : <Project>_context_v<N>.md (latest)
  Project type   : <Scope | Idea Brief | Outcome Proposal>
  Name / stage   : <Snapshot name> / <stage>
  This run will  : <reads … / writes …>, all inside AKAM_Projects/<Project>/
Proceed with this project? (yes / no)
```
Anything other than **yes** means stop. Log it as `guard/skipped`. If the PM names another project, start again at A1 with that name.

### A4. Session lock
- PROJECT stays fixed for the whole command. Pass the **full path** and `confirmed: yes` to every agent.
- If the PM mentions material from another project mid-run, pause and ask whether to switch projects (restart the guard) or ignore it.
- At the end, every file written must be inside PROJECT. Log the list.

## Part B: Agents (first step of every agent)
1. If `PROJECT:` or `confirmed: yes` is missing, return `GUARD FAIL: project not confirmed by PM` and do nothing.
2. Re-check ownership: the latest context's line 1 and Project folder field, as in A2. On failure, return `GUARD FAIL: <check>`.
3. **Read boundary:** only `PROJECT/**`, plus the project type's template in `AKAM_Projects/templates/` (`product-scope-template.md`, `idea-template.md` or `outcome-proposal-template.md`; scope-writer only), your own skills, and the web (web-research agents and URLs in `sources.md`).
4. **Write boundary:** write **only the exact output path(s) the caller gave you**, and always inside PROJECT. Never overwrite an existing versioned file (`*_v<N>.*`). Never write lock files, `log/` or `reports/`; those belong to the main session and the toolkit.
5. **Source purity:** `[S#]` must point to `PROJECT/references/`; `[M#]` and `[W#]` must point to your own Source index; `[V#]` must point to `PROJECT/value/`. If a source seems to be about a different product or project, flag it.
6. Return the list of files written.
