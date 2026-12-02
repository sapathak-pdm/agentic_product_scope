# context-template-outcome.md (stub)

Not generated yet. The PM must first supply `templates/outcome-proposal-template.md` (markdown conversion of
`Unified New Outcome Proposal Template.pdf`).

Recipe, same as `context-template-idea.md`:
1. Copy `context-template.md`; keep line 1, the version line, §1-3 and §5-7 in form.
2. §1 Snapshot: `| Project folder | <Project> |`, `| Project type | outcome |`, then rows from the outcome template's header table.
3. §4 "Outcome evidence (by template section)": one `### <ID> · <Group> › <Section>` block per section, IDs exactly as
   `python3 -I .claude/pmkit/pm.py questions --type outcome` prints them, each with `- No evidence yet.`
4. Save as `context-template-outcome.md` (replacing this stub).
