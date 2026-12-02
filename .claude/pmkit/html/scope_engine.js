/* scope_engine.js: the single implementation of scope-document parsing, rendering and PM edits.
   Injected into reports/<P>_scope.html by pm.py (render_str) and loadable in Node for tests.
   Pure functions only: no DOM, no file access. Callers (the page) handle hashing and I/O. */
(function (root) {
  'use strict';
  // Per-project-type settings (scope | idea | outcome). Pages call configure(D.doc) first; defaults = scope.
  const GROUPS = { Why: 'WHY', Who: 'WHO', What: 'WHAT', How: 'HOW', When: 'WHEN' };
  const CFG = { type: 'scope', label: 'Scope', stem: 'scope', command: '/project-scope' };
  function configure(doc) {
    if (!doc) return CFG;
    Object.assign(CFG, { type: doc.type || CFG.type, label: doc.label || CFG.label, stem: doc.stem || CFG.stem, command: doc.command || CFG.command });
    if (doc.groups && Object.keys(doc.groups).length) { Object.keys(GROUPS).forEach(k => delete GROUPS[k]); Object.assign(GROUPS, doc.groups); }
    return CFG;
  }
  const SCORE = { answered: 1, partial: 0.5, unanswered: 0 };
  const MARKER_RE = /Needs PM input:\*{0,2}\s*([A-Z]+-\d+\.\d+(?:\s*,\s*[A-Z]+-\d+\.\d+)*)/;
  const LIST_RE = /^(\s*)([-*+]|\d+[.)])\s+(.*)$/;
  const HR_RE = /^\s*(-{3,}|\*{3,})\s*$/;
  const TSEP_RE = /^\s*\|?\s*:?-{2,}/;
  const MAX_ANSWER = 4000;

  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#x27;' }[c]));
  const norm = s => String(s).replace(/\s+/g, ' ').trim().toLowerCase();
  const clone = o => JSON.parse(JSON.stringify(o));
  const pad = n => String(n).padStart(2, '0');
  const nowIso = (d = new Date()) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}T${pad(d.getHours())}:${pad(d.getMinutes())}:${pad(d.getSeconds())}`;
  const runId = (d = new Date()) => `R-${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}-${pad(d.getHours())}${pad(d.getMinutes())}${pad(d.getSeconds())}-scope-edit`;
  const isMarker = l => l.trim().startsWith('>') && MARKER_RE.test(l);
  const stripComments = t => t.replace(/<!\-\-[\s\S]*?\-\->/g, '');

  // Python round(): half to even, so JS and pm.py agree on every percentage.
  function pyRound(x) { const f = Math.floor(x), d = x - f; if (Math.abs(d - 0.5) < 1e-9) return f % 2 === 0 ? f : f + 1; return Math.round(x); }

  // ------------------------------------------------------------- scoring (mirror of pm.py score_run)
  function scoreRun(rec) {
    const secs = rec.sections, stage = String(rec.stage || '').includes('EC') ? 'EC' : 'PB';
    const pct = qs => qs.length ? pyRound(100 * qs.reduce((a, q) => a + (SCORE[q.status] || 0), 0) / qs.length) : 0;
    secs.forEach(s => {
      s.pct = pct(s.questions); s.required = s.stage === 'PB' || stage === 'EC';
      s.state = s.pct === 100 ? 'complete' : (s.pct > 0 ? 'partial' : 'missing');
    });
    const allq = secs.flatMap(s => s.questions), reqq = secs.filter(s => s.required).flatMap(s => s.questions), groups = {};
    secs.forEach(s => { (groups[s.group] = groups[s.group] || []).push(...s.questions); });
    const count = qs => Object.fromEntries(Object.keys(SCORE).map(k => [k, qs.filter(q => q.status === k).length]));
    rec.summary = {
      stage, required_pct: pct(reqq), overall_pct: pct(allq),
      groups: Object.fromEntries(Object.entries(groups).map(([g, qs]) => [g, pct(qs)])),
      counts: count(allq), required_counts: count(reqq), total: allq.length, required_total: reqq.length,
    };
    return rec;
  }

  // ------------------------------------------------------------- splitting the raw markdown into segments
  // Segments are contiguous [start,end) line ranges that together cover every line, so unchanged
  // segments are written back byte-for-byte. Headings inside HTML comments are ignored.
  function split(md, lastRun) {
    const lines = md.split('\n');
    const idx = {};
    ((lastRun && lastRun.sections) || []).forEach(s => { if (s.id !== 'HDR-1') idx[s.group + '|' + norm(s.name)] = s; });
    const segs = []; let group = null, title = null, inC = false;
    let cur = { kind: 'header', key: 'HDR-1', id: 'HDR-1', name: 'Document header', group: 'Header', start: 0, heading: false };
    const close = i => { cur.end = i; segs.push(cur); };
    lines.forEach((line, i) => {
      const wasC = inC;
      if (!inC) { const o = line.lastIndexOf('<!-' + '-'); if (o >= 0 && line.indexOf('--' + '>', o) < 0) inC = true; }
      else if (line.includes('--' + '>')) inC = false;
      if (wasC) return;
      const m1 = /^# (.+?)\s*$/.exec(line), m2 = /^## (.+?)\s*$/.exec(line);
      if (m1 && Object.prototype.hasOwnProperty.call(GROUPS, m1[1])) {
        close(i); group = m1[1];
        segs.push({ kind: 'group', key: 'G:' + group, id: GROUPS[group], name: group, group, start: i, end: i + 1, heading: true });
        cur = { kind: 'extra', key: 'X:' + group + ':', id: null, name: '', group, start: i + 1, heading: false };
        return;
      }
      if (m1 && group === null && title === null) {
        title = m1[1];
        if (i > 0) { cur.kind = 'pre'; cur.key = 'PRE'; close(i); }
        segs.push({ kind: 'title', key: 'TITLE', name: title, start: i, end: i + 1, heading: true });
        cur = { kind: 'header', key: 'HDR-1', id: 'HDR-1', name: 'Document header', group: 'Header', start: i + 1, heading: false };
        return;
      }
      if (m2 && group) {
        close(i);
        const name = m2[1], sec = idx[group + '|' + norm(name)];
        const kind = norm(name).startsWith('drafting notes') ? 'notes' : (sec ? 'section' : 'extra');
        cur = { kind, key: sec ? sec.id : 'X:' + group + ':' + norm(name), id: sec ? sec.id : null, name, group, start: i, heading: true };
      }
    });
    close(lines.length);
    // keep keys unique (a repeated extra heading gets a suffix)
    const seen = {};
    segs.forEach(s => { if (seen[s.key]) s.key += '#' + (++seen[s.key]); else seen[s.key] = 1; });
    return { lines, title, segs };
  }

  const bodyLines = (lines, s) => lines.slice(s.start + (s.heading ? 1 : 0), s.end);
  function trimBlank(arr) { let a = 0, b = arr.length; while (a < b && !arr[a].trim()) a++; while (b > a && !arr[b - 1].trim()) b--; return arr.slice(a, b); }
  // Text shown in a section's editor: the body without the managed "Needs PM input" marker lines.
  const editText = (lines, s) => trimBlank(bodyLines(lines, s).filter(l => !isMarker(l))).join('\n');

  // ------------------------------------------------------------- markdown → HTML (small, dependency-free)
  function inline(s) {
    s = esc(s); const codes = [];
    s = s.replace(/`([^`]+)`/g, (m, c) => { codes.push(c); return '\x00' + (codes.length - 1) + '\x00'; });
    s = s.replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
    s = s.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
    s = s.replace(/(?<![\w*])\*(?![\s*])(.+?)(?<![\s*])\*(?![\w*])/g, '<em>$1</em>');
    s = s.replace(/(?<!\w)_(?!\s)(.+?)(?<!\s)_(?!\w)/g, '<em>$1</em>');
    s = s.replace(/\[((?:S|M|W|V)\d+(?:[–-](?:S|M|W|V)?\d+)?|PM[^\]]*)\]/g, '<span class="cite">[$1]</span>');
    return s.replace(/\x00(\d+)\x00/g, (m, i) => '<code>' + codes[+i] + '</code>');
  }
  function cells(row) { let r = row.trim(); if (r.startsWith('|')) r = r.slice(1); if (r.endsWith('|')) r = r.slice(0, -1); return r.split(/(?<!\\)\|/).map(c => c.trim()); }
  function listHtml(items) {
    const out = [], stack = [];
    items.forEach(([ind, ordered, text]) => {
      const tag = ordered ? 'ol' : 'ul';
      while (stack.length && ind < stack[stack.length - 1][0]) out.push(`</li></${stack.pop()[1]}>`);
      if (!stack.length || ind > stack[stack.length - 1][0]) { out.push(`<${tag}>`); stack.push([ind, tag]); } else out.push('</li>');
      out.push('<li>' + text.split('\n').map(inline).join('<br>'));
    });
    while (stack.length) out.push(`</li></${stack.pop()[1]}>`);
    return out.join('');
  }
  const blockStart = (line, nxt) => /^#{1,6}\s/.test(line) || HR_RE.test(line) || line.trim().startsWith('>') || LIST_RE.test(line) ||
    (line.trim().startsWith('|') && nxt != null && TSEP_RE.test(nxt));
  function mdToHtml(lines) {
    if (typeof lines === 'string') lines = stripComments(lines).split('\n');
    const out = [], n = lines.length; let i = 0;
    while (i < n) {
      const line = lines[i], s = line.trim(), nxt = i + 1 < n ? lines[i + 1] : null;
      if (!s) { i++; continue; }
      let m = /^(#{1,6})\s+(.*)$/.exec(line);
      if (m) { const lv = m[1].length; out.push(`<h${lv}>${inline(m[2])}</h${lv}>`); i++; continue; }
      if (HR_RE.test(line)) { out.push('<hr>'); i++; continue; }
      if (s.startsWith('|') && nxt != null && TSEP_RE.test(nxt)) {
        const head = cells(line); i += 2; const rows = [];
        while (i < n && lines[i].trim().startsWith('|')) rows.push(cells(lines[i++]));
        out.push('<table><thead><tr>' + head.map(c => `<th>${inline(c)}</th>`).join('') + '</tr></thead><tbody>' +
          rows.map(r => '<tr>' + r.map(c => `<td>${inline(c)}</td>`).join('') + '</tr>').join('') + '</tbody></table>');
        continue;
      }
      if (s.startsWith('>')) {
        const q = [];
        while (i < n && lines[i].trim().startsWith('>')) q.push(lines[i++].replace(/^\s*>\s?/, ''));
        const mk = MARKER_RE.exec(q.join(' '));
        if (mk) { const ids = mk[1].split(',').map(x => x.trim()).join(', '); out.push(`<p class="marker" data-ids="${esc(ids)}">&#9888;&#65039; <strong>Needs PM input:</strong> ${esc(ids)}</p>`); }
        else out.push('<blockquote>' + mdToHtml(q) + '</blockquote>');
        continue;
      }
      if (LIST_RE.test(line)) {
        const items = [];
        while (i < n) {
          const lm = LIST_RE.exec(lines[i]);
          if (lm) items.push([lm[1].replace(/\t/g, '    ').length, /\d/.test(lm[2][0]), lm[3]]);
          else if (lines[i].trim() && /^[ \t]/.test(lines[i]) && items.length) items[items.length - 1][2] += '\n' + lines[i].trim();
          else break;
          i++;
        }
        out.push(listHtml(items)); continue;
      }
      const para = [s]; i++;
      while (i < n && lines[i].trim() && !blockStart(lines[i], i + 1 < n ? lines[i + 1] : null)) para.push(lines[i++].trim());
      out.push('<p>' + para.map(inline).join(' ') + '</p>');
    }
    return out.join('\n');
  }

  // ------------------------------------------------------------- blocks for the page
  function blocks(md, lastRun) {
    const { lines, title, segs } = split(md, lastRun);
    const meta = {}; ((lastRun && lastRun.sections) || []).forEach(s => { meta[s.id] = s; });
    const out = [];
    segs.forEach(sg => {
      if (sg.kind === 'pre' || sg.kind === 'title') return;
      const b = { key: sg.key, kind: sg.kind, id: sg.id, name: sg.name, group: sg.group };
      if (sg.kind !== 'group') {
        b.html = mdToHtml(stripComments(bodyLines(lines, sg).join('\n')));
        b.edit = editText(lines, sg);
        if (sg.kind === 'extra' && !b.html.trim() && !sg.name) return;
      }
      const m = sg.id && meta[sg.id];
      if (m && sg.kind !== 'group') Object.assign(b, {
        stage: m.stage, required: m.required, pct: m.pct,
        open: m.questions.filter(q => q.status !== 'answered').map(q => ({ id: q.id, text: q.text, status: q.status, note: q.note || '' })),
      });
      out.push(b);
    });
    return { title: title || null, blocks: out };
  }

  // ------------------------------------------------------------- applying PM changes
  function insertPmBullet(lines, start, end, bullet) {
    for (let i = start; i < end; i++) {
      if (lines[i].startsWith('**PM input')) {
        let j = i + 1;
        while (j < end && (lines[j].startsWith('- ') || lines[j].startsWith('  '))) j++;
        lines.splice(j, 0, ...bullet); return;
      }
    }
    let at = end, found = false;
    for (let i = start; i < end; i++) if (MARKER_RE.test(lines[i])) { at = i; found = true; break; }
    if (!found) while (at - 1 > start && (!lines[at - 1].trim() || /^\s*-{3,}\s*$/.test(lines[at - 1]))) at--;
    const block = (at > 0 && lines[at - 1].trim() ? [''] : []).concat(['**PM input:**'], bullet, ['']);
    lines.splice(at, 0, ...block);
  }
  const reEsc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

  /* changes = { answers: {qid: text}, edits: {segKey: newText}, covers: {qid: true} }
     covers = open questions the PM says their section edit answers (only valid for edited sections).
     Returns { text, answered:[qid], covered:[qid], edited:[{key,id,name,group,text}] } or throws Error. */
  function applyChanges(md, lastRun, changes) {
    const { lines, segs } = split(md, lastRun);
    const qmap = {};
    lastRun.sections.forEach(s => s.questions.forEach(q => { qmap[q.id] = { q, sec: s }; }));
    const segBy = Object.fromEntries(segs.map(s => [s.key, s]));
    const answers = [], seen = new Set();
    Object.entries(changes.answers || {}).forEach(([qid, raw]) => {
      const ans = String(raw || '').replace(/\r/g, '').trim();
      if (!ans || seen.has(qid)) return;
      if (!qmap[qid]) throw new Error(`Unknown question id: ${qid}`);
      if (qmap[qid].q.status === 'answered') throw new Error(`${qid} is already answered.`);
      if (ans.length > MAX_ANSWER) throw new Error(`${qid}: answer is longer than ${MAX_ANSWER} characters.`);
      seen.add(qid); answers.push([qid, ans]);
    });
    const edits = {};
    Object.entries(changes.edits || {}).forEach(([key, raw]) => {
      const sg = segBy[key];
      if (!sg || sg.kind === 'group' || sg.kind === 'title' || sg.kind === 'pre') throw new Error(`Unknown section: ${key}`);
      const t = trimBlank(String(raw == null ? '' : raw).replace(/\r/g, '').split('\n')).join('\n');
      if (t !== editText(lines, sg)) edits[key] = t;
    });
    const covered = [];
    Object.entries(changes.covers || {}).forEach(([qid, on]) => {
      if (!on || seen.has(qid)) return;
      const e = qmap[qid];
      if (!e) throw new Error(`Unknown question id: ${qid}`);
      if (e.q.status === 'answered') return;
      if (!(e.sec.id in edits)) throw new Error(`${qid}: tick "answered by my edit" only on a section you edited.`);
      covered.push(qid);
    });
    if (!answers.length && !Object.keys(edits).length) throw new Error('No changes to save.');
    const done = new Set([...answers.map(a => a[0]), ...covered]);

    const bySec = {};
    answers.forEach(([qid, ans]) => { const id = qmap[qid].sec.id; (bySec[id] = bySec[id] || []).push([qid, ans]); });
    const headerFields = (lastRun.sections.find(s => s.id === 'HDR-1') || { questions: [] }).questions.map(q => q.text.replace(/\?$/, ''));
    const out = [];
    segs.forEach(sg => {
      let sl = lines.slice(sg.start, sg.end);
      const touched = sg.key in edits || bySec[sg.id] || sl.some(l => { const m = MARKER_RE.exec(l); return m && m[1].split(',').some(x => done.has(x.trim())); });
      if (!touched) { out.push(...sl); return; }
      if (sg.key in edits) {
        const head = sg.heading ? [sl[0]] : [], rest = sl.slice(head.length), markers = rest.filter(isMarker);
        let lead = 0; while (lead < rest.length && !rest[lead].trim()) lead++;
        const body = edits[sg.key] ? edits[sg.key].split('\n') : [];
        sl = head.concat(rest.slice(0, lead), body, markers.length ? [''].concat(markers) : [], ['']);
      }
      (bySec[sg.id] || []).forEach(([qid, ans]) => {
        const q = qmap[qid].q;
        if (sg.id === 'HDR-1') {
          const field = headerFields[+qid.split('.')[1] - 1] || q.text;
          const one = ans.replace(/\s+/g, ' ').replace(/\|/g, '/');
          const rx = new RegExp('^(\\|\\s*\\*{0,2}' + reEsc(field) + '\\*{0,2}\\s*\\|)[^|]*(\\|)\\s*$');
          const i = sl.findIndex(l => rx.test(l));
          if (i >= 0) sl[i] = sl[i].replace(rx, (m, a, b) => `${a} ${one} [PM] ${b}`);
          else insertPmBullet(sl, 0, sl.length, [`- **${qid}** *${field}:* ${one} [PM]`]);
          return;
        }
        const parts = ans.split('\n');
        insertPmBullet(sl, 0, sl.length, [`- **${qid}** *${q.text}* ${parts[0].trim()} [PM]`].concat(parts.slice(1).filter(p => p.trim()).map(p => '  ' + p.trim())));
      });
      sl = sl.reduce((acc, l) => {
        const m = MARKER_RE.exec(l);
        if (m) {
          const ids = m[1].split(',').map(x => x.trim()).filter(x => !done.has(x));
          if (!ids.length) return acc;
          l = l.slice(0, m.index) + l.slice(m.index, m.index + m[0].length).replace(m[1], ids.join(', ')) + l.slice(m.index + m[0].length);
        }
        acc.push(l); return acc;
      }, []);
      // collapse runs of blank lines inside the changed segment only
      sl = sl.filter((l, i) => !(l === '' && i >= 1 && sl[i - 1] === ''));
      out.push(...sl);
    });
    // answers for template sections that have no heading in the document yet: append, like pm.py did
    Object.keys(bySec).forEach(id => {
      if (id === 'HDR-1' || segs.some(s => s.id === id)) return;
      const sec = lastRun.sections.find(s => s.id === id), sl = ['', `## ${sec.name}`];
      bySec[id].forEach(([qid, ans]) => {
        const parts = ans.split('\n');
        insertPmBullet(sl, 1, sl.length, [`- **${qid}** *${qmap[qid].q.text}* ${parts[0].trim()} [PM]`].concat(parts.slice(1).filter(p => p.trim()).map(p => '  ' + p.trim())));
      });
      out.push(...sl);
    });
    const edited = Object.entries(edits).map(([key, text]) => { const s = segBy[key]; return { key, id: s.id, name: s.name, group: s.group, kind: s.kind, text }; });
    return { text: out.join('\n'), answered: answers.map(a => a[0]), answers, covered, edited };
  }

  /* Everything one Save produces: the new scope text plus the records to append.
     opts = { project, md, lastRun, changes, version (the scope version this save creates), date } */
  function buildSave(opts) {
    const { project, md, lastRun, changes, version } = opts, d = opts.date || new Date();
    const res = applyChanges(md, lastRun, changes);
    const ts = nowIso(d), run = runId(d), vn = version;
    const qmap = {}; lastRun.sections.forEach(s => s.questions.forEach(q => { qmap[q.id] = { q, sec: s }; }));
    const secLabel = s => `${s.id} · ${s.group} › ${s.name}`;
    const rec = clone(lastRun);
    Object.assign(rec, { ts, run, source: 'pm-edit', base_run: lastRun.run, scope_version: vn, warnings: [],
      edited_sections: res.edited.map(e => e.id || e.key) });
    const ans = new Set(res.answered), cov = new Set(res.covered);
    rec.sections.forEach(s => s.questions.forEach(q => {
      if (ans.has(q.id)) Object.assign(q, { status: 'answered', evidence: ['PM'], note: `PM answer saved in scope editor (scope v${vn}); queued for the next context version` });
      else if (cov.has(q.id)) Object.assign(q, { status: 'answered', evidence: ['PM'], note: `Answered by PM edit of the section text (scope v${vn}); queued for the next context version` });
    }));
    scoreRun(rec);
    const pending = [], events = [];
    const ev = (step, type, summary, details, files) => ({ ts, run, skill: 'project-scope', step, type, status: 'ok', actor: 'PM', summary, details: details || [], files: files || [] });
    res.answers.forEach(([qid, a]) => {
      const { q, sec } = qmap[qid], short = a.replace(/\s+/g, ' ');
      pending.push({ ts, run, kind: 'answer', id: qid, section: secLabel(sec), question: q.text, answer: a, scope_version: vn });
      events.push(ev('pm-input', 'decision', `${qid}: ${short.slice(0, 120)}${short.length > 120 ? '…' : ''}`, [`Question: ${q.text}`, 'Queued for next context version']));
    });
    res.edited.forEach(e => {
      const sec = e.id && lastRun.sections.find(s => s.id === e.id);
      const covers = res.covered.filter(qid => qmap[qid].sec.id === e.id);
      if (e.kind !== 'notes') pending.push({ ts, run, kind: 'section-edit', id: e.id || e.key, section: sec ? secLabel(sec) : `${e.group || ''} › ${e.name || e.key}`,
        question: `PM rewrote this section of the ${CFG.label.toLowerCase()}. Treat the text as PM input; keep its citations.`, answer: e.text,
        answers_questions: covers, scope_version: vn });
      events.push(ev('pm-edit', 'write', `${e.name || e.key} edited by PM`, (covers.length ? [`Marked answered by the edit: ${covers.join(', ')}`] : [])
        .concat([e.kind === 'notes' ? 'Drafting notes: not queued for the context' : 'Queued for next context version'])));
    });
    events.push(ev('scope-edit', 'version', `${CFG.label} v${vn} saved from editor (${res.answers.length} answers, ${res.edited.length} section edits)`,
      [`Required ${rec.summary.required_pct}% · overall ${rec.summary.overall_pct}%`, 'Changes queued in log/pm_input_pending.jsonl; next /project-scope folds them into a new context version'],
      [`scopes/${project}_${CFG.stem}.md`, `log/scope_versions/${project}_${CFG.stem}_v${vn}.md`]));
    return { text: res.text, rec, pending, events, answered: res.answered, covered: res.covered, edited: res.edited.map(e => e.id || e.key) };
  }

  // ------------------------------------------------------------- report data (mirrors pm.py builders)
  function evaluationRuns(runs) {
    return runs.map(r => ({ ts: r.ts, run: r.run, context_version: r.context_version || null, summary: r.summary,
      sections: r.sections.map(s => ({ id: s.id, group: s.group, name: s.name, stage: s.stage, pct: s.pct, required: s.required, state: s.state,
        open: s.questions.filter(q => q.status !== 'answered').map(q => q.text) })) }));
  }
  function docState(o) {
    const last = o.runs.length ? o.runs[o.runs.length - 1] : null;
    return { project: o.project, doc: o.doc || null, generated: nowIso(), exists: !!o.md, hash: o.hash, md: o.md,
      scope_version: o.version || null, in_sync: !!o.inSync, context_version: last ? last.context_version || null : null,
      run: last ? last.run : null, summary: last ? last.summary : null, last_run: last, pending_pm_inputs: o.pending || 0, live: null,
      links: { status: `reports/${o.project}_${CFG.stem}_status.html`, evaluation: `reports/${o.project}_evaluation.html`, brief: `${o.project}_brief.html` } };
  }
  function parseJsonl(text) { return String(text || '').split('\n').map(l => l.trim()).filter(Boolean).map(l => { try { return JSON.parse(l); } catch (e) { return null; } }).filter(Boolean); }
  const DATA_RE = /(<\x73cript id="data" type="application\/json">)([\s\S]*?)(<\/\x73cript>)/;
  function readData(html) { const m = DATA_RE.exec(html); return m ? JSON.parse(m[2]) : null; }
  function writeData(html, data) {
    if (!DATA_RE.test(html)) throw new Error('report has no data block');
    const payload = JSON.stringify(data).replace(/</g, '\\u003c');
    return html.replace(DATA_RE, (m, a, b, c) => a + payload + c);
  }

  const API = { GROUPS, CFG, configure, SCORE, MARKER_RE, MAX_ANSWER, esc, nowIso, runId, scoreRun, split, editText, mdToHtml, inline, blocks,
    applyChanges, buildSave, evaluationRuns, docState, parseJsonl, readData, writeData };
  if (typeof module !== 'undefined' && module.exports) module.exports = API; else root.PMScope = API;
})(typeof window !== 'undefined' ? window : this);
