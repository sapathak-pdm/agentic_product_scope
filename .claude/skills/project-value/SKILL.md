---
name: project-value
description: Summarizes the documents in the project's value/ folder (e.g. value confirmation documents from peers, engineering or SRE) into a versioned interactive local HTML report (reports/<Project>_value_v<N>.html). Reads only new documents (per value/_value.lock.md) unless --force is given. Summarize only, with no validation; it doesn't change the context. Usage - /project-value <Project> [--force ["a.pdf,b.pdf"]] [--status]
argument-hint: <Project> [--force ["a.pdf,b.pdf"]] [--status]
---

# /project-value: Value Documents → Versioned Summary

| Option | Meaning |
|---|---|
| *(none)* | summarize new documents in `value/`, carrying earlier summaries forward |
| `--force` | re-read every document in `value/` |
| `--force "a.pdf,b.pdf"` | re-read only these |
| `--status` | show which documents are new or already read, plus the versions, then stop |

## Steps
1. **Run id + guard:** `RUN=$(pm.py new-run value)`, then `pm.py check <Project>`. On failure, stop.
2. **Plan:** `pm.py plan <Project> value [--force] [--force-files …]`, plus `PREV=$(pm.py latest <Project> value)`.
   - Log `--skill project-value --step plan --type plan`, and log the already-read documents as one `skip` event.
   - If `to_read` is empty and there's no `--force`, say "All value documents already summarized (latest v<N>)", point to the latest report, and stop.
   - `--status`: report the plan and stop.
3. **Confirm ⏸:** "This run will: read <n> documents in value/ and write `research/value_summary_v<k>.json` and `reports/<Project>_value_v<k>.html`." Wait for **yes**.
4. **Delegate** to **value-summarizer**:
   - `PROJECT`, `confirmed: yes`
   - `READ:` the `to_read` list
   - `PREVIOUS: $PREV`
   - `OUTPUT: $(pm.py next <Project> value)`
5. **After it returns:**
   - For each document read: `pm.py lock-add <Project> value --file "<name>" --tag V<n> --status Read`, and log `--type read`. Log unreadable ones as `read/fail`.
   - `pm.py build <Project> value` creates `reports/<Project>_value_v<k>.html`.
   - Log `--step value-summary --type version --status ok --summary "Value summary v<k>: <docs> docs, <claims> claims" --file reports/<Project>_value_v<k>.html`.
6. **Report:** give 3–5 headline findings, the themes, any disagreements between documents, and the HTML path. Older versions stay available from the version picker in the report.
