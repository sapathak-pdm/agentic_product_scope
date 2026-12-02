---
name: project-research
description: Researches a project using up to three sub-skills (references, market, internet/blog). Each writes a versioned output (v1, v2…) and logs its own steps. Afterwards a new version of the context file is created automatically. Reference files already read (per the lock file) are never re-read unless --force is given. Usage - /project-research <Project> [--all | --references --market --internet] [--force [files]] [--focus "<text>"] [--status]
argument-hint: <Project> [--all | --references | --market | --internet|--blog] [--force ["a.pdf,b.pdf"]] [--focus "<text>"] [--status]
---

# /project-research: Research → Versioned Findings → New Context Version

**Workflow:** `/project-init` → **`/project-research`** → `/project-scope` (→ `/project-evaluate` runs automatically)

You orchestrate. **Don't read source documents or search the web yourself.** The sub-skills delegate that work to agents.

## Options
| Option | Runs sub-skill | Agent | Versioned output |
|---|---|---|---|
| *(none)* or `--references` | `research-references` | research-reader | `research/references_research_v<N>.md` `[S#]` |
| `--market` | `research-market` | market-researcher | `research/market_research_v<N>.md` `[M#]` |
| `--internet` (alias `--blog`) | `research-internet` | internet-researcher | `research/internet_research_v<N>.md` `[W#]` |
| `--all` | all three, **in parallel** | | all three |
| `--force` | re-read **all** reference files, even ones already read (implies `--references`) | | |
| `--force "a.pdf,b.pdf"` | re-read only the listed reference files | | |
| `--focus "<text>"` | steer the market and internet searches | | |
| `--status` | show the read plan and latest versions only. Reads and writes nothing. | | |

Options combine, e.g. `--references --market`. An unknown option means **stop** and show this table.
Every completed run ends with a **new context version** `<Project>_context_v<N+1>.md` (auto-update; older versions are never touched).

## Step 0: Run id + guard
```bash
RUN=$(python3 .claude/pmkit/pm.py new-run research)
python3 .claude/pmkit/pm.py check <Project>            # project-guard A1–A2
```
On failure, stop. If the project exists, log `--step guard --type guard --status fail`.

## Step 1: Plan (cheap, no documents opened)
- **References:** `python3 .claude/pmkit/pm.py plan <Project> references [--force] [--force-files "a.pdf,b.pdf"]`
  - `to_read` = new files + forced files + new URLs from `sources.md`. **Unchanged files are never re-read** without `--force`.
  - `changed` files (modified since they were read) are skipped by default. Ask about them in Step 2.
  - Any `errors` (for example a `--force` file name that doesn't exist) mean **stop** and show them.
- **Web modes:** latest versions via `pm.py latest <Project> market|internet`. Focus = `--focus`, otherwise built from the latest context (Snapshot plus §2 Key facts). If the Snapshot has no product name or problem and there's no `--focus`, ask the PM for 3–5 keywords or competitors.
- `--status`: show the plan and latest versions, log `plan/ok`, and **stop**.
- If references are selected but `to_read` is empty and no other mode was selected, say "All references already read. Use `--force` to re-read." Log `skip`, then stop.

## Step 2: Confirm ⏸ (project-guard A3)
```
Project check: please confirm
  Project folder : AKAM_Projects/<Project>/      Context: <Project>_context_v<N>.md
  Sub-skills     : references [x] → v<k>   market [ ] → v<k>   internet [ ] → v<k>
  Will READ      : <n> new: … | forced: …
  Will SKIP      : <n> already read | changed since read: … (re-read these? y/n)
  Web focus      : "<focus>"
  Will WRITE     : research/…_v<k>.md files, then <Project>_context_v<N+1>.md, all inside this folder
Proceed? (yes / no)
```
Log `guard/ok` or `guard/skipped`.

## Step 3: Run the sub-skills
Follow each selected sub-skill file exactly. Each one logs its own steps:
- `.claude/skills/research-references/SKILL.md`
- `.claude/skills/research-market/SKILL.md`
- `.claude/skills/research-internet/SKILL.md`

With more than one selected, launch their agents **in parallel** (one message, several Agent calls), then finish each sub-skill's post-processing.

## Step 4: Auto-update the context (new version)
1. `CUR=$(pm.py latest <Project> context)`, `NEW=$(pm.py next <Project> context)`
2. Use the **context-curator** agent with `PROJECT`, `confirmed: yes`, `CURRENT_CONTEXT: $CUR`, `OUTPUT: $NEW`, `RESEARCH:` the version files written in *this* run, and `RUN_LABEL: /project-research <options>`.
3. Verify: `pm.py check <Project>` must pass, and its `context_version` must be the new one. If it fails, log `error/fail` and tell the PM. The previous version is still the latest valid one.
4. Log `--step context-update --type version --status ok --summary "Context v<N+1> created" --file <NEW>`, with `--detail` lines copied from the new version's §7 Change log entry.

## Step 5: Review with the PM
Show a compact packet. **Don't dump whole files.**
- per sub-skill: version written, sources read, skipped, and unreadable, plus 3–5 key findings
- what changed in the context (its §7 entry), and how many §4 template sections (scope, idea or outcome sections, per the project type) now have evidence
- numbered open questions from the new context's §5

If the PM answers questions or corrects facts: log each one as `--step pm-input --type decision --actor PM`, then run the **context-curator** again with `PM_INPUT:` the answers. That creates the next context version. Log it.

## Step 6: Hand-off
"Research done: context is now v<N>. Run `/project-scope <Project>`." The brief has already been rebuilt automatically.
