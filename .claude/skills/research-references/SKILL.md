---
name: research-references
description: Sub-skill of /project-research for reading the project's references/ folder. Reads only new or forced files according to the lock file, writes the next version of research/references_research_v<N>.md, updates the lock, and logs every step. Not invoked directly.
user-invocable: false
---

# Sub-skill: research-references

**Inputs from /project-research:** PROJECT, RUN id, and `plan.to_read`, which already includes the forced files and any changed files the PM approved.
**Log every step** with `--skill project-research --step research-references` (logging standard in `.claude/skills/project-log/SKILL.md`).

1. **Plan log**
   - `--type plan --status ok --summary "<n> to read, <m> already read, <c> changed"`, with the file lists as `--detail`.
   - Already-read files: one `--type skip --status skipped` event that lists them.
2. **Versions**
   - `PREV=$(pm.py latest <Project> references)`, which may be empty.
   - `OUT=$(pm.py next <Project> references)`
3. **Delegate** to **research-reader**:
   - `PROJECT: AKAM_Projects/<Project>/`, `confirmed: yes`
   - `READ:` exactly the `to_read` list (file names in references/ plus URLs)
   - `PREVIOUS: $PREV`, or none
   - `OUTPUT: $OUT`
4. **After it returns**, using its READ MANIFEST:
   - For each source read: `pm.py lock-add <Project> references --file "<name>" --tag S<n> --status Read`, then log `--type read --status ok --actor research-reader --summary "[S<n>] <name>"`.
   - For each unreadable source: `lock-add ... --status "Unreadable: <reason>"`, then log `--type read --status fail`.
   - After lock updates: log `--type lock --status ok --summary "Lock: <n> rows updated"`.
   - Check that `$OUT` exists, then log `--type version --status ok --summary "references_research v<N> written" --file research/references_research_v<N>.md`.
   - If the agent returned `GUARD FAIL` or wrote nothing, log `--type error --status fail` and **don't update the lock**.
5. Return the output path and the agent summary to /project-research.
