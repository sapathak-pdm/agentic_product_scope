---
name: research-market
description: Sub-skill of /project-research for market and competitive web research. Writes the next version of research/market_research_v<N>.md, records the run in the lock file, and logs every step. Not invoked directly.
user-invocable: false
---

# Sub-skill: research-market

**Inputs from /project-research:** PROJECT, RUN id, FOCUS.
**Log every step** with `--skill project-research --step research-market`.

1. Log `--type plan --status ok --summary "Market research planned" --detail "focus: <FOCUS>"`.
2. **Versions**
   - `PREV=$(pm.py latest <Project> market)`
   - `OUT=$(pm.py next <Project> market)`
3. **Delegate** to **market-researcher**:
   - `PROJECT`, `confirmed: yes`
   - `CONTEXT:` the latest context path, for orientation only
   - `FOCUS`
   - `PREVIOUS: $PREV`
   - `OUTPUT: $OUT`
4. **After it returns:**
   - `pm.py lock-web <Project> --mode market --output research/market_research_v<N>.md --focus "<FOCUS>" --sources <n>`
   - Log `--type web --status ok --actor market-researcher --summary "<searches> searches, <n> sources"`. Put the top sources in `--detail`, for example `[M1] title — url`.
   - Check that `$OUT` exists, then log `--type version --status ok --summary "market_research v<N> written" --file research/market_research_v<N>.md`.
   - If there was a failure or `GUARD FAIL`, log `--type error --status fail`.
5. Return the output path and the summary.
