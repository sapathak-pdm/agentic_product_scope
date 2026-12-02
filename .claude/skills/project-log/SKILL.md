---
name: project-log
description: Shows a project's activity across all skills (init, research and its sub-steps, scope, evaluate, value) in an interactive local HTML dashboard with filters, per-skill cards, an activity-by-day chart, and collapsible runs and log lines. Also defines the logging standard every skill follows. Usage - /project-log <Project>
argument-hint: <Project>
---

# /project-log: Activity Dashboard + Logging Standard

## Command
1. **Guard:** `python3 .claude/pmkit/pm.py check <Project>`. If it fails, stop. This command is read-only, so there's no yes/no confirmation.
2. **Rebuild:** `python3 .claude/pmkit/pm.py build <Project> log`
3. Report to the PM in chat, briefly:
   - totals: events, runs, failures, warnings, last activity
   - per skill: number of runs, last run, last status
   - any `fail` or `warn` events from the last 3 runs, one line each
   - the path to open: `AKAM_Projects/<Project>/log/<Project>_log.html` (suggest `! open <path>`)

The dashboard is rebuilt automatically every time any skill logs an event, so it's always current. This command just refreshes it and summarizes.

---

## Logging standard (all skills follow this)
**Storage:** `<Project>/log/events.jsonl` is append-only, one event per line. Only write to it through the toolkit; never edit it by hand.

```bash
RUN=$(python3 .claude/pmkit/pm.py new-run <tag>)          # once per command invocation
python3 .claude/pmkit/pm.py log <Project> --run "$RUN" \
   --skill project-research --step research-market \
   --type web --status ok --actor market-researcher \
   --summary "Market research v2: 11 sources" \
   --detail "focus: Cloudflare, AWS Shield" --file research/market_research_v2.md
```
Each call also rebuilds the log dashboard and the project brief.

| Field | Values |
|---|---|
| `--skill` | the command: `project-init`, `project-research`, `project-scope` (writes the scope, idea brief or outcome proposal), `project-evaluate`, `project-value` |
| `--step` | the sub-step, e.g. `guard`, `research-references`, `research-market`, `research-internet`, `context-update`, `scope-write`, `pm-input`, `evaluate`, `value-summary` |
| `--type` | `init guard plan read skip web write version lock review decision evaluate build error note` |
| `--status` | `ok skipped pending warn fail` |
| `--actor` | `main`, `PM`, or the agent name |

**Rules**
- **Each step logs its own changes, as it happens.** In `/project-research`, every sub-skill logs its plan, reads and skips, the version it wrote, and its lock updates. The context update logs separately.
- One run id per command invocation, shared by all of its steps.
- Summaries are a single line under 120 characters. Lists go in `--detail`; project-relative paths go in `--file`.
- Log failures too (`--type error --status fail`), including a `GUARD FAIL` returned by an agent.
- Never log secrets or document contents. Short summaries only.
- `/project-brief` never logs.
