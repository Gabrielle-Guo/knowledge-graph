"""Compare a submitted graph with the current one and print a readable summary (Markdown).
python3 scripts/diff_graph.py current.json submitted.json"""
import json, sys

cur_p, sub_p = sys.argv[1:3]
print(f"## `{sub_p}`\n")
try:
    sub = json.load(open(sub_p, encoding='utf-8'))
    assert isinstance(sub.get('nodes'), list) and isinstance(sub.get('edges'), list)
except Exception as e:
    print(f"**This file is not a graph the page can open:** {e}\n"); sys.exit(1)
cur = json.load(open(cur_p, encoding='utf-8'))


def name(n):
    return n.get('code') or n.get('name') or (n.get('label') or '?').replace('\n', ' ')


def one(s, k=160):
    s = ' '.join(str(s or '').split()); return s if len(s) <= k else s[:k - 1] + '…'


cn, sn = {n['id']: n for n in cur['nodes']}, {n['id']: n for n in sub['nodes']}
both = {**cn, **sn}
ename = lambda e: f"{name(both[e['a']]) if e['a'] in both else '?'} → {name(both[e['b']]) if e['b'] in both else '?'}"
ce, se = {e['id']: e for e in cur['edges']}, {e['id']: e for e in sub['edges']}
out, moved = [], 0
for i in sn.keys() - cn.keys(): out.append(f"- **New circle** {name(sn[i])}: {one(sn[i].get('note') or sn[i].get('todo'))}")
for i in cn.keys() - sn.keys(): out.append(f"- **Removed circle** {name(cn[i])}")
for i in cn.keys() & sn.keys():
    a, b = cn[i], sn[i]
    if (a.get('x'), a.get('y')) != (b.get('x'), b.get('y')): moved += 1
    for k, lab in (('label', 'name'), ('code', 'code'), ('note', 'note'), ('signs', 'signs'), ('todo', 'to draw'), ('t', 'kind')):
        if (a.get(k) or '') != (b.get(k) or ''):
            out.append(f"- **{name(b)}** {lab}: ~~{one(a.get(k)) or '—'}~~ → {one(b.get(k)) or '—'}")
    ia, ib = a.get('img') or {}, b.get('img') or {}
    if (ia.get('src'), ia.get('asset')) != (ib.get('src'), ib.get('asset')) and (ia or ib):
        out.append(f"- **{name(b)}** new picture" if ib else f"- **{name(b)}** picture removed")
for i in se.keys() - ce.keys(): e = se[i]; out.append(f"- **New link** {ename(e)} ({e.get('k')}): `{e.get('l') or ''}` — {one(e.get('note'))}")
for i in ce.keys() - se.keys(): e = ce[i]; out.append(f"- **Removed link** {ename(e)}: `{e.get('l') or ''}`")
for i in ce.keys() & se.keys():
    a, b = ce[i], se[i]
    if (a['a'], a['b']) != (b['a'], b['b']): out.append(f"- **Link moved** {ename(a)} → now {ename(b)}")
    if (a.get('l') or '') != (b.get('l') or ''): out.append(f"- **{ename(b)}** functions: `{a.get('l') or ''}` → `{b.get('l') or ''}`")
    if a.get('k') != b.get('k'): out.append(f"- **{ename(b)}** kind: {a.get('k')} → {b.get('k')}")
    if (a.get('note') or '') != (b.get('note') or ''): out.append(f"- **{ename(b)}** note: ~~{one(a.get('note')) or '—'}~~ → {one(b.get('note')) or '—'}")
if moved: out.append(f"- {moved} circle(s) moved on the board")
print(f"{len(sub['nodes'])} circles, {len(sub['edges'])} links (now: {len(cur['nodes'])} circles, {len(cur['edges'])} links). Saved {sub.get('savedAt', '?')}.\n")
print('\n'.join(sorted(out, key=lambda s: not s.startswith('- **New') and not s.startswith('- **Removed'))) if out else 'No differences from the current graph.')
print()
