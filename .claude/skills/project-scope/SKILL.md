---
name: project-scope
description: Writes the project's scope document (<Project>/scopes/<Project>_scope.md, the only file in that folder) in the format of the fixed template AKAM_Projects/templates/product-scope-template.md, using ONLY the latest context version. Answers each template question only when the context supports it and never invents content. Produces an interactive report of unanswered questions and a section-completion log, plus an HTML view of the scope (Word-exportable) with an optional local editor where the PM fills gaps and saves new scope versions. Then refreshes /project-evaluate. Usage - /project-scope <Project> [--section Why|Who|What|How|When]
argument-hint: <Project> [--section Why|Who|What|How|When]
---

# /project-scope: Context → Scope Document + Open-Question Report

**Inputs:** the latest `<Project>_context_v<N>.md` (the **only** knowledge source), plus the fixed template `AKAM_Projects/templates/product-scope-template.md`, which never changes.
**Outputs:**
| File | What |
|---|---|
| `scopes/<Project>_scope.md` | the scope; **the only file allowed in `scopes/`** |
| `log/scope_runs.jsonl` | per-run, per-section, per-question status log (append-only) |
| `reports/<Project>_scope_status.html` | interactive: open questions by section, plus a section-completion log across runs |
| `reports/<Project>_evaluation.html` | refreshed automatically (see /project-evaluate) |
| `reports/<Project>_scope.html` | the scope as a document: section TOC with completion, open questions inline, export to Word (.doc → Save As .docx), HTML or PDF. Editable: open it as a file in Chrome/Edge (Save writes into the project folder after a one-time folder prompt) or through `pm.py serve`. Other browsers show it read-only |
| `log/scope_versions/<Project>_scope_v<N>.md` | every scope version (scope-writer runs and editor saves). Never edited |
| `log/pm_input_pending.jsonl` | PM answers (`kind: answer`) and section rewrites (`kind: section-edit`) saved in the editor that aren't in the context yet |

## Step 0: Run id + guard
`RUN=$(python3 .claude/pmkit/pm.py new-run scope)`, then `pm.py check <Project>`. On failure, stop and log it.

## Step 1: Prerequisites
- `AKAM_Projects/templates/product-scope-template.md` exists. If it doesn't, stop.
- `scopes/` contains nothing except `<Project>_scope.md`. If there are other files, **stop** and ask the PM to move them; don't delete anything.
- The latest context has evidence in §4. If every block says "No evidence yet", warn the PM and suggest `/project-research <Project> --all` first. Continue only if the PM says so.
- Run `pm.py plan <Project> references`. If `to_read` isn't empty, warn that the context may be missing those files and suggest `/project-research`. Don't block.
- **Pending PM input:** run `pm.py pm-queue <Project> --json`. If `pending > 0`, the PM saved answers in the scope editor that aren't in the context yet. Tell the PM how many, and plan to fold them in first (Step 2a), so the regenerated scope doesn't drop them.
- Log `--skill project-scope --step prerequisites --type plan`.

## Step 2: Confirm ⏸ (project-guard A3)
"This run will: write `scopes/<Project>_scope.md` from `<Project>_context_v<N>.md` and update the scope status and evaluation reports." Wait for **yes**, and log it. If PM input is pending, add: "First, fold <n> saved PM answers into `<Project>_context_v<N+1>.md`."

## Step 2a: Fold in saved PM answers (only if pending)
1. Use the **context-curator** with `CURRENT_CONTEXT` = latest, `OUTPUT` = `pm.py next <Project> context`, and `PM_INPUT:` the `items` from `pm-queue --json` (each has `kind`, `id`, `question`, `answer`, `section`). They are PM decisions, tagged `[PM]`. For `kind: section-edit`, `answer` is the PM's full rewrite of that scope section: carry its new or changed facts into the matching §4 block, keep any [S#]/[M#]/[W#] citations it contains, and tag the rest `[PM]`; `answers_questions` lists the question IDs the PM marked answered by it.
2. Verify with `pm.py check <Project>` (it must show the new version), then run `pm.py pm-queue <Project> --applied v<N+1>`.
3. Log `--step context-update --type version --status ok --summary "Context v<N+1> created from <n> saved PM answers" --file <new context>`.
4. Draft from this new version in Step 3.

## Step 3: Draft (delegate)
1. `python3 .claude/pmkit/pm.py questions --json > AKAM_Projects/<Project>/log/.scope_questions.json`. This is the question index (stable IDs such as `WHY-1.1`).
2. Use the **scope-writer** agent with:
   - `PROJECT`, `confirmed: yes`
   - `CONTEXT:` the latest context path
   - `TEMPLATE: AKAM_Projects/templates/product-scope-template.md`
   - `QUESTIONS: <Project>/log/.scope_questions.json`
   - `OUTPUT: <Project>/scopes/<Project>_scope.md`
   - `STATUS_OUTPUT: <Project>/log/.scope_status_pending.json`
   - `SECTION:` only if `--section` was given
3. Log `--step scope-write --type write --actor scope-writer --file scopes/<Project>_scope.md`.

## Step 4: Record status + build reports
```bash
python3 .claude/pmkit/pm.py scope-record <Project> --run "$RUN"
```
This validates the agent's status file against the question index, appends to `log/scope_runs.jsonl`, saves the scope as the next `log/scope_versions/<Project>_scope_v<N>.md`, and rebuilds the scope-status report, the evaluation, the scope document (`reports/<Project>_scope.html`) and the brief. Then:
- Delete `log/.scope_questions.json`.
- Log `--step scope-status --type evaluate --summary "Required <x>% · overall <y>% · <u> unanswered"`, putting any warnings (missing question IDs) in `--detail` with `--status warn`.

## Step 5: PM input ⏸ (closes the gaps)
- Show the **required-for-stage** unanswered and partial questions, grouped by section, with their IDs. Also point to `reports/<Project>_scope_status.html`.
- Offer two ways to answer:
  - **In chat:** "Reply by ID, e.g. `WHY-1.1: …`. Say 'skip' to stop here." For each answer, log `--step pm-input --type decision --actor PM --summary "<ID>: <short answer>"`. Then run the **context-curator** with `PM_INPUT:` the answers. That creates context v<N+1>; log it. Repeat Steps 3–4 so the scope uses the new version.
  - **In the scope editor:** the PM opens `reports/<Project>_scope.html` in **Chrome or Edge** (no server needed). Each section has **✎ Edit** (Markdown, with preview and "my edit answers this question" ticks) and each open question has an answer box. **Save** asks once for the `<Project>` folder, refuses any other folder name, then writes only the changed sections: answers become `[PM]` bullets in a **PM input:** block (header answers fill the header table), *Needs PM input* markers are trimmed, the next `log/scope_versions/<Project>_scope_v<N>.md` is saved, a `pm-edit` record goes to `log/scope_runs.jsonl`, changes are queued in `log/pm_input_pending.jsonl`, `pm-input`/`pm-edit`/`scope-edit` events are logged, and the scope, status, evaluation, log and brief pages are refreshed in place. If the scope changed on disk since the page loaded, Save stops and offers **Reload from folder**; drafts are kept in the browser. In other browsers, or if the PM prefers, start `python3 .claude/pmkit/pm.py serve <Project>` with `run_in_background` and give them the URL it prints (127.0.0.1 only); Save does the same through the server. Stop the server when the PM is done. All edit logic lives in `.claude/pmkit/html/scope_engine.js`.
- **Hybrid rule:** editor answers may reach the scope before the context, but they're always queued, and the next `/project-scope` run folds them into a new context version first (Step 2a). The context stays the single source for every regenerated scope. Answers given in chat still go to the context first.

## Step 6: Evaluate + wrap up
- Follow `/project-evaluate`'s summary step (the reports are already rebuilt). Report the required %, the change since the last run, and the top blockers.
- If this run folded in saved editor input (Step 2a), say so and tell the PM to refresh the open scope page (browser refresh, or **↻ Reload from folder**) before downloading: **Export › Download Word/HTML** always exports the current scope file, so it now has the rewritten version.
- Tell the PM which files to open: the scope document (`reports/<Project>_scope.html`, exportable to Word), the scope-status report, and the evaluation. Mention that they can edit and save the scope by opening it in Chrome/Edge (or via `pm.py serve <Project>`). The Word export leaves out "Drafting notes" by default; remind them to remove those from the .md before sharing it.
