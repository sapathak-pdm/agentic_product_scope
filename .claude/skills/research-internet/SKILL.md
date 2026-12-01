---
name: research-internet
description: Sub-skill of /project-research for internet and blog research (news, trends, incidents, thought leadership, sentiment, blog angles). Writes the next version of research/internet_research_v<N>.md, records the run in the lock file, and logs every step. Not invoked directly.
user-invocable: false
---

# Sub-skill: research-internet

**Inputs from /project-research:** PROJECT, RUN id, FOCUS.
**Log every step** with `--skill project-research --step research-internet`.

1. Log `--type plan --status ok --summary "Internet research planned" --detail "focus: <FOCUS>"`.
2. **Versions**
   - `PREV=$(pm.py latest <Project> internet)`
   - `OUT=$(pm.py next <Project> internet)`
3. **Delegate** to **internet-researcher**:
   - `PROJECT`, `confirmed: yes`
   - `CONTEXT:` the latest context path
   - `FOCUS`
   - `PREVIOUS: $PREV`
   - `OUTPUT: $OUT`
4. **After it returns:**
   - `pm.py lock-web <Project> --mode internet --output research/internet_research_v<N>.md --focus "<FOCUS>" --sources <n>`
   - Log `--type web --status ok --actor internet-researcher --summary "<searches> searches, <n> sources"`, with the top sources as `--detail`.
   - Check that `$OUT` exists, then log `--type version --status ok --summary "internet_research v<N> written" --file research/internet_research_v<N>.md`.
   - If there was a failure or `GUARD FAIL`, log `--type error --status fail`.
5. Return the output path and the summary.
