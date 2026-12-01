---
name: project-evaluate
description: Evaluates how complete the product scope is, based on the per-question status log written by /project-scope (log/scope_runs.jsonl). Shows overall and stage-required completion, per-group and per-section completion, top blockers, and the trend across runs in an interactive local HTML report. Refreshed automatically every time /project-scope runs. Usage - /project-evaluate <Project>
argument-hint: <Project>
---

# /project-evaluate: Degree of Completion

**Input:** `<Project>/log/scope_runs.jsonl`, which `/project-scope` appends to on every run.
**Output:** `<Project>/reports/<Project>_evaluation.html`. It isn't versioned; the trend across runs is shown inside it.

## How completion is scored
- Each template question (from the question index, `pm.py questions`) scores **answered = 1**, **partial = 0.5**, **unanswered = 0**.
- **Section %** is the average over its questions. **Required %** counts only the sections required at the document stage: Product Brief means the [PB] sections; EC means all sections. **Overall %** covers every section.
- Section states: complete (100%), partial (above 0%), missing (0%).

## Steps
1. **Guard:** `python3 .claude/pmkit/pm.py check <Project>`. This command is read-only, so there's no confirmation.
2. If `log/scope_runs.jsonl` doesn't exist, say "No scope runs yet. Run `/project-scope <Project>` first." and stop.
3. **Rebuild:** `python3 .claude/pmkit/pm.py build <Project> evaluate`
4. **Log:** `RUN=$(pm.py new-run evaluate)`, then `pm.py log <Project> --run "$RUN" --skill project-evaluate --step evaluate --type evaluate --status ok --summary "Required <x>% (Δ <d> pts) · overall <y>%"`
5. **Summarize in chat**, reading the numbers from the last line of `scope_runs.jsonl`:
   - required % and overall %, and the change since the previous run
   - completion by group (Why / Who / What / How / When)
   - the top 5 blockers (required sections with the lowest %) and how many questions are open in each
   - the path: `reports/<Project>_evaluation.html`

`/project-scope` runs this automatically at the end of every run (the reports are rebuilt by `pm.py scope-record`).
