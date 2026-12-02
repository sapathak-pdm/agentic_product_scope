#!/usr/bin/env python3
"""
pmkit: shared helper for the PM workspace skills. Run from anywhere:
    python3 .claude/pmkit/pm.py <command> ...

Project checks
  check <Project> [--init]              strict folder/name/context checks (JSON out, exit 1 on failure)
  latest <Project> <kind>               path of the latest version (kinds: context references market internet value)
  next <Project> <kind>                 path for the next version
Source tracking (lock files)
  plan <Project> references|value [--force] [--force-files "a.pdf,b.pdf"]
  lock-add <Project> references|value --file <name> --tag <S1> [--status Read]
  lock-web <Project> --mode market|internet --output <file> --focus "<text>" --sources <n>
Scope
  questions [<Project>] [--json] [--type T]   question index parsed from the type's template in templates/
  scope-record <Project> --run <RUN>    validate log/.scope_status_pending.json, append to log/scope_runs.jsonl,
                                        snapshot log/scope_versions/<P>_scope_v<N>.md, rebuild reports
  serve <Project> [--port 8765] [--no-open]
                                        optional local scope editor server (127.0.0.1 only). Not needed in Chrome/Edge:
                                        reports/<P>_scope.html opened as a file saves straight into the project folder.
                                        Either way: edit sections / answer gaps, Save = new scope version + status
                                        record + PM-input queue + refreshed reports (logic: html/scope_engine.js)
  pm-queue <Project> [--json] [--applied vN]
                                        list PM answers waiting to be folded into the next context version /
                                        mark them applied after the context-curator ran
Logging & reports
  new-run <tag>
  log <Project> --run R --skill S [--step X] --type T --status ok --summary "..." [--actor A] [--detail ..] [--file ..]
  build <Project> log|brief|scope|scope-doc|evaluate|value|all
  hook-refresh                          (used by the PostToolUse hook; rebuilds the brief for any touched project)
"""
import argparse
import datetime as dt
import hashlib
import html as _html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]            # .../AKAM_Projects
KIT = Path(__file__).resolve().parent
TEMPLATES = ROOT / "templates"
SCOPE_HEADER_FIELDS = ["Target Release Date", "Aha Epic(s) Link", "Document Status", "Document Stage",
                       "Document Owner", "Product Manager", "Product Architect", "Engineering Manager", "Program Manager"]
# Project types. Every project has exactly one type (project.json); a project without project.json is a "scope"
# project (the original workspace behaviour). The "document" is the one file in scopes/: <P>_<stem>.md.
# groups=None means the groups are the template's own "# <Group>" headings (every "# " line after the title).
DOC_TYPES = {
    "scope": {"label": "Scope", "title": "Product Scope Document", "stem": "scope",
              "template": "product-scope-template.md", "context_template": "context-template.md",
              "guide": "scope-template-guide", "stage_default": "Product Brief",
              "stage_labels": {"PB": "Product Brief", "EC": "Execute Commit"},
              "groups": {"Why": "WHY", "Who": "WHO", "What": "WHAT", "How": "HOW", "When": "WHEN"},
              "header_fields": SCOPE_HEADER_FIELDS},
    "idea": {"label": "Idea Brief", "title": "Idea Brief", "stem": "idea",
             "template": "idea-template.md", "context_template": "context-template-idea.md",
             "guide": "idea-template-guide", "stage_default": "Idea",
             "stage_labels": {"PB": "Idea brief", "EC": "Idea brief"}, "groups": None, "header_fields": None},
    "outcome": {"label": "Outcome Proposal", "title": "Outcome Proposal", "stem": "outcome",
                "template": "outcome-proposal-template.md", "context_template": "context-template-outcome.md",
                "guide": "outcome-template-guide", "stage_default": "Proposal",
                "stage_labels": {"PB": "Proposal", "EC": "Later stage"}, "groups": None, "header_fields": None},
}
DEFAULT_TYPE = "scope"
RESERVED = {".claude", "templates", "scopes", "log", "reports"}
NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*$")
TYPES = ["init", "guard", "plan", "read", "skip", "web", "write", "version", "lock",
         "review", "decision", "evaluate", "build", "error", "note"]
STATUSES = ["ok", "skipped", "pending", "warn", "fail"]
NON_SOURCES = {"_research.lock.md", "_value.lock.md", "sources.md", ".DS_Store"}


def now():
    return dt.datetime.now().isoformat(timespec="seconds")


def die(msg, code=1):
    print(msg, file=sys.stderr)
    sys.exit(code)


# ---------------------------------------------------------------- projects
def folder_names():
    return sorted(p.name for p in ROOT.iterdir() if p.is_dir() and not p.name.startswith("."))


def type_file(project):
    return ROOT / project / "project.json"


def project_type(project):
    """'scope' | 'idea' | 'outcome'. No project.json = legacy scope project. Raises ValueError if the file is invalid."""
    f = type_file(project)
    if not f.exists():
        return DEFAULT_TYPE
    try:
        t = json.loads(f.read_text(encoding="utf-8")).get("type")
    except (json.JSONDecodeError, AttributeError) as e:
        raise ValueError(f"{project}/project.json is not valid JSON: {e}")
    if t not in DOC_TYPES:
        raise ValueError(f"{project}/project.json has unknown type '{t}' (use: {', '.join(DOC_TYPES)}).")
    return t


def doc_type(project):
    return DOC_TYPES[project_type(project)]


def set_project_type(project, t, force=False):
    if t not in DOC_TYPES:
        die(f"Unknown project type '{t}'. Use one of: {', '.join('--' + k for k in DOC_TYPES)}.")
    f = type_file(project)
    if f.exists() and not force:
        try:
            cur = project_type(project)
        except ValueError:
            cur = None
        if cur == t:
            return {"type": t, "changed": False}
        die(f"{project} is already a '{cur}' project. Its type cannot change after init (use --force only to repair a bad project.json).")
    if not f.exists() and not force and project_type(project) != t and (
            scope_path_for(project, "scope").exists() or (ROOT / project / "log" / "scope_runs.jsonl").exists()):
        die(f"{project} already has a scope document/runs, so it is a 'scope' project.")
    f.write_text(json.dumps({"type": t, "created": now()}, indent=2) + "\n", encoding="utf-8")
    return {"type": t, "changed": True}


def scope_path_for(project, t):
    return ROOT / project / "scopes" / f"{project}_{DOC_TYPES[t]['stem']}.md"


def doc_cfg(project):
    """Per-type config sent to the HTML pages and scope_engine.js (the pages hold no type-specific text)."""
    t = project_type(project)
    c = DOC_TYPES[t]
    return {"type": t, "label": c["label"], "title": c["title"], "stem": c["stem"], "stage_labels": c["stage_labels"],
            "stage_default": c["stage_default"], "groups": groups_for(t), "command": "/project-scope"}


def kind_spec(project, kind):
    p = ROOT / project
    return {
        "context": (p, f"{project}_context", ".md"),
        "references": (p / "research", "references_research", ".md"),
        "market": (p / "research", "market_research", ".md"),
        "internet": (p / "research", "internet_research", ".md"),
        "value": (p / "research", "value_summary", ".json"),
        "value-html": (p / "reports", f"{project}_value", ".html"),
        "scope-ver": (p / "log" / "scope_versions", f"{project}_{doc_type(project)['stem']}", ".md"),
    }[kind]


def versions(project, kind):
    folder, stem, ext = kind_spec(project, kind)
    out = []
    if folder.is_dir():
        rx = re.compile(re.escape(stem) + r"_v(\d+)" + re.escape(ext) + "$")
        for f in folder.iterdir():
            m = rx.match(f.name)
            if m:
                out.append((int(m.group(1)), f))
    return sorted(out)


def latest(project, kind):
    v = versions(project, kind)
    return v[-1] if v else (0, None)


def next_path(project, kind):
    folder, stem, ext = kind_spec(project, kind)
    n = latest(project, kind)[0] + 1
    return n, folder / f"{stem}_v{n}{ext}"


def check_project(name, init=False):
    res = {"ok": False, "project": name, "errors": [], "similar": []}
    if not NAME_RE.match(name or ""):
        res["errors"].append("Invalid name: use letters, digits, '_' or '-' only (no spaces), starting with a letter or digit.")
    if name in RESERVED:
        res["errors"].append(f"'{name}' is a reserved folder, not a project.")
    names = folder_names()
    if name not in names:   # exact, case-sensitive (macOS paths are case-insensitive)
        res["errors"].append(f"No folder named exactly '{name}' under AKAM_Projects/.")
        low = name.lower().replace("-", "_")
        res["similar"] = [n for n in names if n not in RESERVED and
                          (n.lower().replace("-", "_") == low or low in n.lower() or n.lower() in low)]
    if res["errors"]:
        return res
    d = ROOT / name
    try:
        res["type"] = project_type(name)
        res["type_declared"] = type_file(name).exists()
    except ValueError as e:
        res["errors"].append(str(e))
        return res
    if not init and not (d / "references").is_dir():   # /project-init creates references/ itself
        res["errors"].append("Missing references/ folder.")
    n, ctx = latest(name, "context")
    res["context"] = str(ctx.relative_to(ROOT)) if ctx else None
    res["context_version"] = f"v{n}" if ctx else None
    if not init:
        if not ctx:
            res["errors"].append(f"No {name}_context_v<N>.md found. Run /project-init {name}.")
        else:
            text = ctx.read_text(encoding="utf-8")
            first = text.splitlines()[0].strip() if text else ""
            if first != f"# PROJECT CONTEXT: {name}":
                res["errors"].append(f"Context line 1 is '{first}', expected '# PROJECT CONTEXT: {name}'.")
            if not re.search(r"^\|\s*Project folder\s*\|\s*" + re.escape(name) + r"\s*\|", text, re.M):
                res["errors"].append(f"Context Snapshot 'Project folder' field is not '{name}'.")
    res["ok"] = not res["errors"]
    return res


def require(name):
    r = check_project(name)
    if not r["ok"]:
        die("PROJECT CHECK FAILED: " + "; ".join(r["errors"]))
    return ROOT / name


# ---------------------------------------------------------------- lock files
LOCKS = {
    "references": ("references", "_research.lock.md"),
    "value": ("value", "_value.lock.md"),
}
LOCK_HEADER = """# {title}: {project}
<!-- Maintained by pmkit (.claude/pmkit/pm.py). Records which source files were read and when.
     Files listed as Read are NOT re-read unless you use --force. Do not edit sizes or dates by hand. -->

## Files
| File | Size (bytes) | Modified | Read on | Tag | Status |
|---|---|---|---|---|---|
"""
WEB_HEADER = """
## Web research runs
| Mode | Run on | Output | Focus | Sources |
|---|---|---|---|---|
"""


def lock_path(project, which):
    sub, fname = LOCKS[which]
    return ROOT / project / sub / fname


def ensure_lock(project, which):
    lp = lock_path(project, which)
    lp.parent.mkdir(exist_ok=True)
    if not lp.exists():
        title = "Research lock" if which == "references" else "Value lock"
        lp.write_text(LOCK_HEADER.format(title=title, project=project) +
                      (WEB_HEADER if which == "references" else ""), encoding="utf-8")
    return lp


def md_table_rows(text, header_start):
    """Rows of the first markdown table whose header starts with header_start."""
    rows, on = [], False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("| " + header_start) or s.startswith("|" + header_start):
            on = True
            continue
        if on:
            if s.startswith("|---") or s.startswith("| ---"):
                continue
            if s.startswith("|"):
                rows.append([c.strip() for c in s.strip("|").split("|")])
            else:
                break
    return rows


def lock_files(project, which):
    lp = ensure_lock(project, which)
    rows = md_table_rows(lp.read_text(encoding="utf-8"), "File |")
    return {r[0]: {"size": r[1], "mtime": r[2], "read_on": r[3], "tag": r[4], "status": r[5]}
            for r in rows if len(r) >= 6}


def file_stat(path):
    st = path.stat()
    return str(st.st_size), dt.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M")


def plan(project, which, force=False, force_files=None):
    d = ROOT / project / LOCKS[which][0]
    d.mkdir(exist_ok=True)
    locked = lock_files(project, which)
    disk = {f.name: f for f in sorted(d.iterdir()) if f.is_file() and f.name not in NON_SOURCES and not f.name.startswith(".")}
    force_files = set(force_files or [])
    out = {"project": project, "source": which, "new": [], "unchanged": [], "changed": [],
           "removed": [], "forced": [], "urls_new": [], "to_read": []}
    unknown = force_files - set(disk)
    if unknown:
        out["errors"] = [f"--force file not found: {u}" for u in sorted(unknown)]
    for name, f in disk.items():
        size, mtime = file_stat(f)
        row = locked.get(name)
        if force or name in force_files:
            out["forced"].append(name)
        elif not row or not row["status"].startswith(("Read", "Unreadable")):
            out["new"].append(name)
        elif row["size"] != size or row["mtime"] != mtime:
            out["changed"].append(name)
        else:
            out["unchanged"].append(name)
    out["removed"] = [n for n in locked if n not in disk and not n.startswith("http") and locked[n]["status"] != "Removed"]
    if which == "references":
        src = d / "sources.md"
        if src.exists():
            urls = [u.strip() for u in src.read_text(encoding="utf-8").splitlines() if u.strip().startswith("http")]
            out["urls_new"] = [u for u in urls if force or u not in locked]
    out["to_read"] = out["new"] + out["forced"] + out["urls_new"]
    return out


def lock_add(project, which, fname, tag, status):
    lp = ensure_lock(project, which)
    text = lp.read_text(encoding="utf-8")
    src = ROOT / project / LOCKS[which][0] / fname
    if fname.startswith("http"):
        size, mtime = "-", "-"
    elif src.exists():
        size, mtime = file_stat(src)
    else:
        size, mtime = "-", "-"
    row = f"| {fname} | {size} | {mtime} | {dt.date.today().isoformat()} | {tag} | {status} |"
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if l.strip().startswith(f"| {fname} |"):
            lines[i] = row
            break
    else:
        # insert after the last row of the Files table
        idx = next(i for i, l in enumerate(lines) if l.strip().startswith("| File |"))
        j = idx + 2
        while j < len(lines) and lines[j].strip().startswith("|"):
            j += 1
        lines.insert(j, row)
    lp.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return row


def lock_web(project, mode, output, focus, sources):
    lp = ensure_lock(project, "references")
    text = lp.read_text(encoding="utf-8").rstrip("\n")
    if "## Web research runs" not in text:
        text += "\n" + WEB_HEADER.rstrip("\n")
    text += f"\n| {mode} | {now().replace('T', ' ')} | {output} | {focus.replace('|', '/')} | {sources} |"
    lp.write_text(text + "\n", encoding="utf-8")


# ---------------------------------------------------------------- template questions
def template_text(t):
    p = TEMPLATES / DOC_TYPES[t]["template"]
    if not p.exists():
        die(f"Template missing for type '{t}': templates/{DOC_TYPES[t]['template']}")
    return re.sub(r"<!--.*?-->", "", p.read_text(encoding="utf-8"), flags=re.S)


def groups_for(t):
    """{group name: ID prefix}. Scope: fixed. Others: every '# ' heading after the title line, prefix = its letters (max 5, unique)."""
    if DOC_TYPES[t]["groups"]:
        return dict(DOC_TYPES[t]["groups"])
    p = TEMPLATES / DOC_TYPES[t]["template"]
    if not p.exists():
        return {}
    out, used, seen_title = {}, set(), False
    for line in template_text(t).splitlines():
        m = re.match(r"^# (.+?)\s*$", line)
        if not m:
            continue
        if not seen_title:
            seen_title = True
            continue
        base = (re.sub(r"[^A-Z]", "", m.group(1).upper()) or "SEC")[:5]
        pre, n = base, 1
        while pre in used:   # letters only (the editor's marker regex expects [A-Z]+-n.n)
            n += 1
            pre = base[:4] + chr(ord("A") + n - 1 if n <= 26 else ord("Z"))
        used.add(pre)
        out[m.group(1)] = pre
    return out


def header_fields_for(t):
    """Document header fields = first column of the template's first table (scope: the fixed 9 fields)."""
    if DOC_TYPES[t]["header_fields"]:
        return list(DOC_TYPES[t]["header_fields"])
    rows = md_table_rows(template_text(t), "Field |") or md_table_rows(template_text(t), "Field|")
    return [r[0].strip("* ") for r in rows if r and r[0].strip("* ")]


def questions(t=DEFAULT_TYPE):
    GROUPS = groups_for(t)
    text = template_text(t)
    hf = header_fields_for(t)
    sections = ([{"id": "HDR-1", "group": "Header", "name": "Document header", "stage": "PB",
                  "questions": [{"id": f"HDR-1.{i+1}", "text": f"{f}?"} for i, f in enumerate(hf)]}] if hf else [])
    group, counters, cur, seen_title = None, {}, None, False
    for line in text.splitlines():
        m1 = re.match(r"^# (.+?)\s*$", line)
        m2 = re.match(r"^## (.+?)\s*$", line)
        if m1 and not seen_title and m1.group(1) not in GROUPS:
            seen_title = True
            continue
        if m1 and m1.group(1) in GROUPS:
            seen_title = True
            group = m1.group(1)
            continue
        if m2 and group:
            counters[group] = counters.get(group, 0) + 1
            cur = {"id": f"{GROUPS[group]}-{counters[group]}", "group": group, "name": m2.group(1),
                   "stage": "PB", "questions": []}
            sections.append(cur)
            continue
        s = line.strip()
        if cur is not None and s.startswith("*") and s.endswith("*") and len(s) > 2:
            body = s.strip("*").strip()
            tag = re.match(r"^\[([^\]]+)\]\s*", body)
            if tag:
                cur["stage"] = "EC" if tag.group(1).startswith("EC") else "PB"
                body = body[tag.end():]
            for sent in re.split(r"(?<=[?.])\s+(?=[A-Z(])", body):
                sent = sent.strip()
                if not sent or sent.startswith(("(See", "Can be written")) or "http" in sent:
                    continue
                cur["questions"].append({"id": f"{cur['id']}.{len(cur['questions'])+1}", "text": sent})
    return sections


# ---------------------------------------------------------------- logging
def events_path(project):
    return ROOT / project / "log" / "events.jsonl"


def read_jsonl(path):
    out = []
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    return out


def append_jsonl(path, obj):
    path.parent.mkdir(exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------- scope scoring
SCORE = {"answered": 1.0, "partial": 0.5, "unanswered": 0.0}


def score_run(rec):
    secs, stage = rec["sections"], ("EC" if "EC" in (rec.get("stage") or "") else "PB")
    def pct(qs):
        return round(100 * sum(SCORE.get(q["status"], 0) for q in qs) / len(qs)) if qs else 0
    for s in secs:
        s["pct"] = pct(s["questions"])
        s["required"] = (s["stage"] == "PB") or stage == "EC"
        s["state"] = "complete" if s["pct"] == 100 else ("partial" if s["pct"] > 0 else "missing")
    allq = [q for s in secs for q in s["questions"]]
    reqq = [q for s in secs if s["required"] for q in s["questions"]]
    groups = {}
    for s in secs:
        groups.setdefault(s["group"], []).extend(s["questions"])
    rec["summary"] = {
        "stage": stage,
        "required_pct": pct(reqq), "overall_pct": pct(allq),
        "groups": {g: pct(qs) for g, qs in groups.items()},
        "counts": {k: sum(1 for q in allq if q["status"] == k) for k in SCORE},
        "required_counts": {k: sum(1 for q in reqq if q["status"] == k) for k in SCORE},
        "total": len(allq), "required_total": len(reqq),
    }
    return rec


def scope_record(project, run):
    d = require(project)
    pend = d / "log" / ".scope_status_pending.json"
    if not pend.exists():
        die(f"No {pend.relative_to(ROOT)} to record (scope-writer must write it).")
    data = json.loads(pend.read_text(encoding="utf-8"))
    given = {q["id"]: q for q in data.get("questions", [])}
    secs, unknown = questions(project_type(project)), set(given)
    for s in secs:
        for q in s["questions"]:
            g = given.get(q["id"], {})
            unknown.discard(q["id"])
            st = g.get("status", "unanswered")
            q.update({"status": st if st in SCORE else "unanswered",
                      "evidence": g.get("evidence", []), "note": g.get("note", "")})
    rec = {"ts": now(), "run": run, "context_version": data.get("context_version"),
           "stage": data.get("stage", doc_type(project)["stage_default"]),
           "doc_type": project_type(project),
           "scope_file": f"scopes/{project}_{doc_type(project)['stem']}.md", "sections": secs,
           "warnings": [f"unknown question id: {u}" for u in sorted(unknown)] +
                       [f"missing status for {q['id']}" for s in secs for q in s["questions"] if q["id"] not in given]}
    rec["scope_version"] = snapshot_scope(project)
    score_run(rec)
    append_jsonl(d / "log" / "scope_runs.jsonl", rec)
    pend.unlink()
    return rec


# ---------------------------------------------------------------- context parsing (for the brief)
def md_section(text, number):
    m = re.search(r"^## " + str(number) + r"\..*?$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1).strip() if m else ""


def bullets(block):
    return [re.sub(r"^[-*]\s+", "", l.strip()) for l in block.splitlines()
            if re.match(r"^\s*[-*]\s+\S", l) and not l.strip().startswith("<!--")]


# ---------------------------------------------------------------- HTML building
def render_str(template, title, data):
    base = (KIT / "html" / "base.css").read_text(encoding="utf-8")
    html = (KIT / "html" / template).read_text(encoding="utf-8")
    if "/*__SCOPE_ENGINE__*/" in html:
        html = html.replace("/*__SCOPE_ENGINE__*/", (KIT / "html" / "scope_engine.js").read_text(encoding="utf-8"))
    # "<" is escaped so no data (e.g. HTML comments in the scope markdown) can end or confuse the <script> block
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    return html.replace("/*__BASE_CSS__*/", base).replace("__TITLE__", _html.escape(title)).replace("__DATA_JSON__", payload)


def render(template, title, data, out):
    out.parent.mkdir(exist_ok=True)
    out.write_text(render_str(template, title, data), encoding="utf-8")
    return out


def rel(project, path):
    return str(Path(path).resolve().relative_to((ROOT / project).resolve()))


def build_log(project):
    d = ROOT / project
    ev = read_jsonl(events_path(project))
    return render("log.html", f"{project} · Activity Log",
                  {"project": project, "generated": now(), "events": ev},
                  d / "log" / f"{project}_log.html")


def scope_runs(project):
    return [score_run(r) for r in read_jsonl(ROOT / project / "log" / "scope_runs.jsonl")]


def build_scope(project):
    d = ROOT / project
    runs = scope_runs(project)
    t = project_type(project)
    return render("scope_status.html", f"{project} · {DOC_TYPES[t]['label']} Status",
                  {"project": project, "doc": doc_cfg(project), "generated": now(), "runs": runs,
                   "template_sections": questions(t)},
                  d / "reports" / f"{project}_{DOC_TYPES[t]['stem']}_status.html")


def build_evaluate(project):
    d = ROOT / project
    runs = scope_runs(project)
    slim = [{"ts": r["ts"], "run": r["run"], "context_version": r.get("context_version"),
             "summary": r["summary"],
             "sections": [{"id": s["id"], "group": s["group"], "name": s["name"], "stage": s["stage"],
                           "pct": s["pct"], "required": s["required"], "state": s["state"],
                           "open": [q["text"] for q in s["questions"] if q["status"] != "answered"]}
                          for s in r["sections"]]} for r in runs]
    return render("evaluate.html", f"{project} · {doc_type(project)['label']} Evaluation",
                  {"project": project, "doc": doc_cfg(project), "generated": now(), "runs": slim},
                  d / "reports" / f"{project}_evaluation.html")


def build_value(project):
    d = ROOT / project
    n, src = latest(project, "value")
    if not src:
        die("No research/value_summary_v<N>.json yet. Run /project-value first.")
    data = json.loads(src.read_text(encoding="utf-8"))
    data.update({"project": project, "version": f"v{n}", "generated": now(),
                 "history": [f"{project}_value_v{i}.html" for i, _ in versions(project, "value")]})
    folder, stem, ext = kind_spec(project, "value-html")
    return render("value.html", f"{project} · Value Summary v{n}", data, folder / f"{stem}_v{n}{ext}")


def build_brief(project):
    d = ROOT / project
    ctxn, ctx = latest(project, "context")
    text = ctx.read_text(encoding="utf-8") if ctx else ""
    snap = {r[0]: r[1] for r in md_table_rows(md_section(text, 1), "Field |") if len(r) >= 2} if text else {}
    files = []
    for f in sorted(d.rglob("*")):
        if f.is_file() and f.name != ".DS_Store" and "/." not in str(f.relative_to(d)):
            files.append({"path": str(f.relative_to(d)), "size": f.stat().st_size,
                          "mtime": dt.datetime.fromtimestamp(f.stat().st_mtime).strftime("%Y-%m-%d %H:%M")})
    research = {}
    for k in ["references", "market", "internet", "value"]:
        research[k] = [{"v": f"v{i}", "path": rel(project, p)} for i, p in versions(project, k)]
    refplan = plan(project, "references") if (d / "references").is_dir() else {}
    valplan = plan(project, "value") if (d / "value").is_dir() else {}
    runs = scope_runs(project)
    last_scope = runs[-1]["summary"] if runs else None
    ev = read_jsonl(events_path(project))
    stem = doc_type(project)["stem"]
    data = {
        "project": project, "generated": now(),
        "context": {"version": f"v{ctxn}" if ctx else None, "path": rel(project, ctx) if ctx else None,
                    "history": [{"v": f"v{i}", "path": rel(project, p)} for i, p in versions(project, "context")],
                    "snapshot": snap,
                    "key_facts": bullets(md_section(text, 2))[:10],
                    "decisions": bullets(md_section(text, 3))[:10],
                    "open_questions": bullets(md_section(text, 5))[:12]},
        "research": research,
        "references": {"locked": lock_files(project, "references") if (d / "references").is_dir() else {},
                       "plan": refplan},
        "value": {"plan": valplan,
                  "reports": [{"v": f"v{i}", "path": f"reports/{project}_value_v{i}.html"} for i, _ in versions(project, "value")]},
        "doc": doc_cfg(project),
        "scope": {"exists": scope_path(project).exists(),
                  "path": f"scopes/{project}_{stem}.md", "summary": last_scope, "runs": len(runs),
                  "status_html": f"reports/{project}_{stem}_status.html",
                  "doc_html": f"reports/{project}_{stem}.html",
                  "version": latest(project, "scope-ver")[0] or None,
                  "pending_pm_inputs": len(read_jsonl(d / "log" / "pm_input_pending.jsonl")),
                  "evaluation_html": f"reports/{project}_evaluation.html"},
        "log": {"html": f"log/{project}_log.html", "count": len(ev), "recent": ev[-12:][::-1]},
        "files": files,
    }
    return render("brief.html", f"{project} · Project Brief", data, d / f"{project}_brief.html")


# ---------------------------------------------------------------- scope document: HTML view, editor, versions
MAX_SCOPE_BYTES = 2_000_000
MAX_RECORDS = 500


class ScopeConflict(Exception):
    pass


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def scope_path(project):
    return scope_path_for(project, project_type(project))


def snapshot_scope(project):
    """Save the current scope as the next log/scope_versions/<P>_scope_v<N>.md unless unchanged. Returns N."""
    sp = scope_path(project)
    if not sp.exists():
        return None
    text = sp.read_text(encoding="utf-8")
    n, p = latest(project, "scope-ver")
    if p and p.read_text(encoding="utf-8") == text:
        return n
    n, newp = next_path(project, "scope-ver")
    newp.parent.mkdir(parents=True, exist_ok=True)
    newp.write_text(text, encoding="utf-8")
    return n


def scope_doc_state(project, live=None):
    """Data for reports/<P>_scope.html. The page parses, renders and edits the raw markdown itself
    with html/scope_engine.js (the single implementation of scope edits)."""
    d = ROOT / project
    sp = scope_path(project)
    text = sp.read_text(encoding="utf-8") if sp.exists() else ""
    if text and not versions(project, "scope-ver"):
        snapshot_scope(project)
    vn, vp = latest(project, "scope-ver")
    runs = scope_runs(project)
    last = runs[-1] if runs else None
    return {
        "project": project, "doc": doc_cfg(project), "generated": now(), "exists": bool(text), "hash": sha(text) if text else None, "md": text,
        "scope_version": vn or None, "in_sync": bool(vp) and vp.read_text(encoding="utf-8") == text,
        "context_version": last.get("context_version") if last else None,
        "run": last["run"] if last else None, "summary": last["summary"] if last else None, "last_run": last,
        "pending_pm_inputs": len(read_jsonl(d / "log" / "pm_input_pending.jsonl")), "live": live,
        "links": {"status": f"reports/{project}_{doc_type(project)['stem']}_status.html", "evaluation": f"reports/{project}_evaluation.html",
                  "brief": f"{project}_brief.html"},
    }


def build_scope_doc(project):
    d = ROOT / project
    if not scope_path(project).exists():
        die(f"No scopes/{project}_{doc_type(project)['stem']}.md yet. Run /project-scope {project} first.")
    st = scope_doc_state(project)
    return render("scope_doc.html", f"{project} · {doc_type(project)['title']}", st,
                  d / "reports" / f"{project}_{doc_type(project)['stem']}.html")


def commit_edit(project, payload):
    """Write one Save from the scope editor in server mode. The page computes the change with scope_engine.js
    (new scope text, status record, PM-input queue items, log events); this checks it against the files on
    disk, writes the next scope version, appends the records, and rebuilds every report."""
    d = require(project)
    sp = scope_path(project)
    if not sp.exists():
        raise ValueError("No document yet.")
    text = sp.read_text(encoding="utf-8")
    if sha(text) != payload.get("base_hash"):
        raise ScopeConflict("The scope changed on disk since this page loaded. Reload to get the latest version; your drafts are kept.")
    raw_runs = read_jsonl(d / "log" / "scope_runs.jsonl")
    if not raw_runs:
        raise ValueError("No scope run recorded yet.")
    new_text, rec = payload.get("scope_md"), payload.get("run")
    pending, events = payload.get("pending") or [], payload.get("events") or []
    if not isinstance(new_text, str) or not new_text.strip() or len(new_text.encode("utf-8")) > MAX_SCOPE_BYTES:
        raise ValueError("Invalid scope text.")
    if new_text == text:
        raise ValueError("No changes to save.")
    if not isinstance(rec, dict) or rec.get("base_run") != raw_runs[-1]["run"]:
        raise ScopeConflict("The scope status changed since this page loaded. Reload to get the latest version; your drafts are kept.")
    if payload.get("version") != latest(project, "scope-ver")[0] + 1:
        raise ScopeConflict("A newer scope version was saved since this page loaded. Reload; your drafts are kept.")
    try:
        ids = [(s["id"], [q["id"] for q in s["questions"]]) for s in rec["sections"]]
        ok = ids == [(s["id"], [q["id"] for q in s["questions"]]) for s in raw_runs[-1]["sections"]] and \
            all(q.get("status") in SCORE for s in rec["sections"] for q in s["questions"])
    except (KeyError, TypeError, AttributeError):
        ok = False
    if not ok:
        raise ValueError("Invalid status record.")
    for lst in (pending, events):
        if not isinstance(lst, list) or len(lst) > MAX_RECORDS or not all(isinstance(x, dict) for x in lst):
            raise ValueError("Invalid log records.")
    tmp = sp.with_suffix(".md.tmp")
    tmp.write_text(new_text.replace("\r\n", "\n"), encoding="utf-8")
    tmp.replace(sp)
    vn = snapshot_scope(project)
    rec.update({"scope_version": vn, "source": "pm-edit"})
    score_run(rec)
    append_jsonl(d / "log" / "scope_runs.jsonl", rec)
    for it in pending:
        it["scope_version"] = vn
        append_jsonl(d / "log" / "pm_input_pending.jsonl", it)
    for ev in events:
        ev.update({"skill": "project-scope", "actor": "PM"})
        append_jsonl(events_path(project), ev)
    build_log(project); build_scope(project); build_evaluate(project); build_scope_doc(project); build_brief(project)
    return {"scope_version": vn, "run": rec.get("run"), "summary": rec["summary"]}


def pm_queue(project, applied_context=None):
    d = require(project)
    pend = d / "log" / "pm_input_pending.jsonl"
    items = read_jsonl(pend)
    if applied_context:
        for it in items:
            it.update({"applied_ts": now(), "applied_context": applied_context})
            append_jsonl(d / "log" / "pm_input_applied.jsonl", it)
        if pend.exists():
            pend.unlink()
        build_scope_doc(project) if scope_path(project).exists() else None
    return items


def serve(project, port=8765, open_browser=True):
    import secrets
    import threading
    import webbrowser
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from urllib.parse import urlparse
    d = require(project)
    if not scope_path(project).exists():
        die(f"No scopes/{project}_{doc_type(project)['stem']}.md yet. Run /project-scope {project} first.")
    stem = doc_type(project)["stem"]
    token, lock, cfg = secrets.token_urlsafe(24), threading.Lock(), {}
    readonly = {f"/reports/{project}_{stem}_status.html": d / "reports" / f"{project}_{stem}_status.html",
                f"/reports/{project}_evaluation.html": d / "reports" / f"{project}_evaluation.html",
                f"/{project}_brief.html": d / f"{project}_brief.html"}

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, code, body, ctype="application/json"):
            b = body.encode("utf-8") if isinstance(body, str) else body
            self.send_response(code)
            for k, v in [("Content-Type", f"{ctype}; charset=utf-8"), ("Content-Length", str(len(b))),
                         ("Cache-Control", "no-store"), ("X-Content-Type-Options", "nosniff"),
                         ("Referrer-Policy", "no-referrer"), ("X-Frame-Options", "DENY")]:
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(b)

        def _json(self, code, obj):
            self._send(code, json.dumps(obj, ensure_ascii=False))

        def _host_ok(self):
            return self.headers.get("Host", "") in cfg["hosts"]

        def do_GET(self):
            if not self._host_ok():
                return self._send(403, "Forbidden", "text/plain")
            path = urlparse(self.path).path
            if path in ("/", "/index.html"):
                st = scope_doc_state(project, live={"token": token})
                return self._send(200, render_str("scope_doc.html", f"{project} · {doc_type(project)['title']}", st), "text/html")
            if path == "/api/state":
                return self._json(200, scope_doc_state(project, live={"token": token}))
            if path in readonly and readonly[path].exists():
                return self._send(200, readonly[path].read_bytes(), "text/html")
            return self._send(404, "Not found", "text/plain")

        def do_POST(self):
            origin = self.headers.get("Origin")
            if not self._host_ok() or self.headers.get("X-PM-Token") != token or (origin and origin not in cfg["origins"]):
                return self._json(403, {"ok": False, "error": "Forbidden"})
            if urlparse(self.path).path != "/api/save":
                return self._json(404, {"ok": False, "error": "Not found"})
            try:
                length = int(self.headers.get("Content-Length", "0"))
            except ValueError:
                length = 0
            if length <= 0 or length > 8_000_000:
                return self._json(413, {"ok": False, "error": "Request too large or empty"})
            try:
                body = json.loads(self.rfile.read(length).decode("utf-8"))
                if not isinstance(body, dict):
                    raise ValueError("Invalid request")
                with lock:
                    res = commit_edit(project, body)
            except ScopeConflict as e:
                return self._json(409, {"ok": False, "error": str(e)})
            except (ValueError, KeyError, json.JSONDecodeError) as e:
                return self._json(400, {"ok": False, "error": str(e)})
            except SystemExit:
                return self._json(400, {"ok": False, "error": "Project check failed"})
            print(f"SAVED {stem} v{res['scope_version']} ({res['run']})", flush=True)
            return self._json(200, {"ok": True, "result": res, "state": scope_doc_state(project, live={"token": token})})

    try:
        srv = ThreadingHTTPServer(("127.0.0.1", port), H)
    except OSError:
        srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    p = srv.server_address[1]
    cfg["hosts"] = {f"127.0.0.1:{p}", f"localhost:{p}"}
    cfg["origins"] = {f"http://{h}" for h in cfg["hosts"]}
    url = f"http://127.0.0.1:{p}/"
    print(f"{doc_type(project)['label']} editor for {project}: {url}\nEdits are saved into {project}/ only. Press Ctrl+C to stop.", flush=True)
    if open_browser:
        webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


BUILDERS = {"log": build_log, "brief": build_brief, "scope": build_scope,
            "evaluate": build_evaluate, "value": build_value, "scope-doc": build_scope_doc}


def build(project, what):
    if what == "all":
        out = [build_log(project)]
        if (ROOT / project / "log" / "scope_runs.jsonl").exists():
            out += [build_scope(project), build_evaluate(project)]
        if scope_path(project).exists():
            out.append(build_scope_doc(project))
        out.append(build_brief(project))
        return out
    return [BUILDERS[what](project)]


# ---------------------------------------------------------------- CLI
def main():
    ap = argparse.ArgumentParser(description="PM workspace toolkit")
    sp = ap.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("check"); a.add_argument("project"); a.add_argument("--init", action="store_true")
    a = sp.add_parser("latest"); a.add_argument("project"); a.add_argument("kind")
    a = sp.add_parser("next"); a.add_argument("project"); a.add_argument("kind")
    a = sp.add_parser("plan"); a.add_argument("project"); a.add_argument("which", choices=list(LOCKS))
    a.add_argument("--force", action="store_true"); a.add_argument("--force-files", default="")
    a = sp.add_parser("lock-add"); a.add_argument("project"); a.add_argument("which", choices=list(LOCKS))
    a.add_argument("--file", required=True); a.add_argument("--tag", default="-"); a.add_argument("--status", default="Read")
    a = sp.add_parser("lock-web"); a.add_argument("project"); a.add_argument("--mode", required=True, choices=["market", "internet"])
    a.add_argument("--output", required=True); a.add_argument("--focus", default=""); a.add_argument("--sources", default="0")
    a = sp.add_parser("questions"); a.add_argument("project", nargs="?", default=None); a.add_argument("--json", action="store_true")
    a.add_argument("--type", choices=list(DOC_TYPES), default=None, help="template type (default: the project's type, else scope)")
    a = sp.add_parser("set-type"); a.add_argument("project"); a.add_argument("type", choices=list(DOC_TYPES))
    a.add_argument("--force", action="store_true")
    a = sp.add_parser("type"); a.add_argument("project")
    a = sp.add_parser("scope-record"); a.add_argument("project"); a.add_argument("--run", required=True)
    a = sp.add_parser("pm-queue"); a.add_argument("project"); a.add_argument("--json", action="store_true")
    a.add_argument("--applied", metavar="CONTEXT_VERSION", default=None, help="mark all pending answers as folded into this context version")
    a = sp.add_parser("serve"); a.add_argument("project"); a.add_argument("--port", type=int, default=8765)
    a.add_argument("--no-open", action="store_true")
    a = sp.add_parser("new-run"); a.add_argument("tag", nargs="?", default="run")
    a = sp.add_parser("log"); a.add_argument("project"); a.add_argument("--run", required=True)
    a.add_argument("--skill", required=True); a.add_argument("--step", default="")
    a.add_argument("--type", required=True, choices=TYPES); a.add_argument("--status", required=True, choices=STATUSES)
    a.add_argument("--actor", default="main"); a.add_argument("--summary", required=True)
    a.add_argument("--detail", action="append", default=[]); a.add_argument("--file", action="append", default=[])
    a.add_argument("--ts", default=None); a.add_argument("--no-build", action="store_true")
    a = sp.add_parser("build"); a.add_argument("project"); a.add_argument("what", choices=list(BUILDERS) + ["all"])
    sp.add_parser("hook-refresh")
    a = ap.parse_args()

    if a.cmd == "check":
        r = check_project(a.project, a.init)
        print(json.dumps(r, indent=2))
        sys.exit(0 if r["ok"] else 1)
    if a.cmd == "latest":
        require(a.project) if a.kind != "context" else None
        n, p = latest(a.project, a.kind)
        print(p.relative_to(ROOT) if p else "")
    elif a.cmd == "next":
        n, p = next_path(a.project, a.kind)
        print(p.relative_to(ROOT))
    elif a.cmd == "plan":
        require(a.project)
        ff = [x.strip() for x in a.force_files.split(",") if x.strip()]
        print(json.dumps(plan(a.project, a.which, a.force, ff), indent=2))
    elif a.cmd == "lock-add":
        require(a.project)
        print(lock_add(a.project, a.which, a.file, a.tag, a.status))
    elif a.cmd == "lock-web":
        require(a.project)
        lock_web(a.project, a.mode, a.output, a.focus, a.sources)
        print("LOCK: web run recorded")
    elif a.cmd == "questions":
        if a.project:
            require(a.project)
        q = questions(a.type or (project_type(a.project) if a.project else DEFAULT_TYPE))
        if a.json:
            print(json.dumps(q, indent=2))
        else:
            for s in q:
                print(f"{s['id']:8} [{s['stage']}] {s['group']} > {s['name']}")
                for x in s["questions"]:
                    print(f"   {x['id']:10} {x['text']}")
            print(f"\n{len(q)} sections, {sum(len(s['questions']) for s in q)} questions")
    elif a.cmd == "set-type":
        check = check_project(a.project, init=True)
        if not check["ok"]:
            die("PROJECT CHECK FAILED: " + "; ".join(check["errors"]))
        print(json.dumps(set_project_type(a.project, a.type, a.force)))
    elif a.cmd == "type":
        r = check_project(a.project, init=True)
        if not r["ok"]:
            die("PROJECT CHECK FAILED: " + "; ".join(r["errors"]))
        c = DOC_TYPES[r["type"]]
        print(json.dumps({"type": r["type"], "declared": r["type_declared"], "label": c["label"], "stem": c["stem"],
                          "template": f"templates/{c['template']}", "context_template": c["context_template"],
                          "guide": c["guide"], "document": f"scopes/{a.project}_{c['stem']}.md",
                          "stage_default": c["stage_default"]}, indent=2))
    elif a.cmd == "scope-record":
        rec = scope_record(a.project, a.run)
        build_scope(a.project); build_evaluate(a.project); build_scope_doc(a.project); build_brief(a.project)
        print(json.dumps({"recorded": True, "summary": rec["summary"], "warnings": rec["warnings"]}, indent=2))
    elif a.cmd == "pm-queue":
        items = pm_queue(a.project, a.applied)
        if a.json or a.applied:
            print(json.dumps({"pending": 0 if a.applied else len(items), "applied": len(items) if a.applied else 0,
                              "items": items}, indent=2, ensure_ascii=False))
        else:
            print(f"{len(items)} PM answers pending for the next context version")
            for it in items:
                print(f"  {it['id']:10} {' '.join(it['answer'].split())[:100]}")
    elif a.cmd == "serve":
        serve(a.project, a.port, not a.no_open)
    elif a.cmd == "new-run":
        print(f"R-{dt.datetime.now():%Y%m%d-%H%M%S}-{a.tag}")
    elif a.cmd == "log":
        d = require(a.project)
        ev = {"ts": a.ts or now(), "run": a.run, "skill": a.skill, "step": a.step or a.skill,
              "type": a.type, "status": a.status, "actor": a.actor, "summary": a.summary,
              "details": a.detail, "files": a.file}
        append_jsonl(events_path(a.project), ev)
        if not a.no_build:
            build_log(a.project); build_brief(a.project)
        print(f"LOGGED [{a.type}/{a.status}] {a.summary}")
    elif a.cmd == "build":
        require(a.project)
        for p in build(a.project, a.what):
            print(f"BUILT {p.relative_to(ROOT)}")
    elif a.cmd == "hook-refresh":
        try:
            payload = json.load(sys.stdin)
            fp = Path((payload.get("tool_input") or {}).get("file_path", "")).resolve()
            parts = fp.relative_to(ROOT).parts
            if parts and check_project(parts[0])["ok"] and not fp.name.endswith(".html"):
                if len(parts) == 3 and parts[1] == "scopes" and fp.name == f"{parts[0]}_{doc_type(parts[0])['stem']}.md":
                    build_scope_doc(parts[0])
                build_brief(parts[0])
        except Exception:
            pass
        sys.exit(0)


if __name__ == "__main__":
    main()
