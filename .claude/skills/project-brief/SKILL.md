---
name: project-brief
description: One-page interactive local HTML summary of everything in a project folder (<Project>/<Project>_brief.html). Shows the Snapshot, key facts, context and research versions, sources read or unread, document completion (scope, idea brief or outcome proposal, by project type), value reports, recent activity, and all files, with links to the logs and reports, plus a suggested next step. Auto-updated whenever any skill changes anything. Not logged or versioned. Usage - /project-brief <Project>
argument-hint: <Project>
---

# /project-brief: Project Landing Page

**Output:** `AKAM_Projects/<Project>/<Project>_brief.html`. It's always overwritten and is **not versioned**. **Nothing is logged.**

## When it updates (automatically)
- every time any skill logs an event (`pm.py log …` rebuilds it)
- every time `/project-scope` records a run (any project type) (`pm.py scope-record`)
- after any Write or Edit to a file inside a project folder, through the PostToolUse hook in `.claude/settings.json` (`pm.py hook-refresh`)

Files you add outside Claude Code (for example dropping a PDF into `references/`) appear the next time any of these happen, or when you run this command.

## Steps
1. `python3 .claude/pmkit/pm.py check <Project>`. If it fails, stop. This command is read-only, so there's no confirmation.
2. `python3 .claude/pmkit/pm.py build <Project> brief`
3. Summarize in chat in 6 lines or fewer: the context version, how many references have been read and how many are new, the latest research versions, the project type and the required document %, the latest value version, and the **suggested next step**. Then give the path to open (`! open AKAM_Projects/<Project>/<Project>_brief.html`).

**Don't** call `pm.py log` from this skill.
