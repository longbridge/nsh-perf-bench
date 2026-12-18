#!/usr/bin/env python3
"""Compare two result folders: scripts/compare.py <new> <old> [out.md]

<new> holds every implementation (rust-gpui and the NSH hosts on the current NSH),
<old> holds the NSH hosts on the previous NSH. For each NSH host and phase the table
lists GPUI Fast, NSH now, NSH before and the change; rows where NSH got slower than
before (more than 10%) or is behind GPUI Fast (more than 10%) are marked.
"""
import json, pathlib, statistics, sys

def load(d):
    out = {}
    for f in pathlib.Path(d).glob('run*/*.json'):
        r = json.loads(f.read_text())
        out.setdefault((r['implementation'], r['scenario']), []).append(r)
    return out

def med(xs):
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else None

def phase(runs, name):
    return [p for r in runs for p in r['phases'] if p['name'] == name]

def metrics(runs, sc):
    """(label, value, lower is better) per phase."""
    rows = []
    if not runs:
        return rows
    rows.append(('startup', 'Startup to first frame ms', med(r['startup_first_frame_ms'] for r in runs)))
    for p in runs[0]['phases']:
        n = p['name']
        if n in ('warmup', 'cooldown'):
            continue
        ps = phase(runs, n)
        rows.append((n, 'CPU %', med(q['cpu_pct'] for q in ps)))
        if sc == 'animation':
            rows.append((n, 'fps', med(q['fps'] for q in ps)))
        if sc in ('quotes', 'interaction'):
            v = med(((q.get('frame_link') or {}).get('verified_ms') or {}).get('p50') for q in ps)
            if v is None:
                v = med(q['tick_to_frame_ms']['p50'] if q['tick_to_frame_ms']['n'] else None for q in ps)
            lbl = 'Trigger to frame p50 ms' if sc == 'interaction' else 'Push to frame p50 ms'
            rows.append((n, lbl, v))
        if sc == 'compute':
            for task, s in ps[0]['compute_ms']:
                rows.append((n, f'{task} p50 ms', med(dict(q['compute_ms']).get(task, {}).get('p50') for q in ps)))
    return rows

def fmt(v):
    return 'n/a' if v is None else (f'{v:.1f}' if abs(v) >= 10 else f'{v:.2f}')

def main():
    new, old = load(sys.argv[1]), load(sys.argv[2])
    L = ['Cells are the median of the runs. CPU: one core = 100%. Lower is better except fps.',
         'Flags: **slower** = NSH 0.10.1 is >10% worse than the previous NSH; **behind** = NSH 0.10.1 is >10% worse than GPUI Fast.', '']
    for sc in ('quotes', 'animation', 'interaction', 'compute'):
        ref = {(n, l): v for n, l, v in metrics(new.get(('rust-gpui', sc), []), sc)}
        for impl in ('nsh-tsx', 'nsh-hybrid', 'nsh-rust'):
            now = metrics(new.get((impl, sc), []), sc)
            if not now:
                continue
            before = {(n, l): v for n, l, v in metrics(old.get((impl, sc), []), sc)}
            L += [f'### {sc} · {impl}', '',
                  '| Phase | Metric | GPUI Fast | NSH 0.10.1 | NSH before | Change | Flags |',
                  '|---|---|---|---|---|---|---|']
            for n, l, v in now:
                g, b = ref.get((n, l)), before.get((n, l))
                hi = l == 'fps'
                ch = 'n/a' if v is None or not b else f'{(v - b) / b * 100:+.0f}%'
                flags = []
                tol = 0.10
                floor = 0.5 if 'CPU' in l else 0.3
                if v is not None and b is not None and (b - v if hi else v - b) > max(tol * b, floor):
                    flags.append('**slower**')
                if v is not None and g is not None and (g - v if hi else v - g) > max(tol * g, floor):
                    flags.append('**behind**')
                L.append(f'| {n} | {l} | {fmt(g)} | {fmt(v)} | {fmt(b)} | {ch} | {" ".join(flags)} |')
            L.append('')
    text = '\n'.join(L) + '\n'
    if len(sys.argv) > 3:
        pathlib.Path(sys.argv[3]).write_text(text)
    print(text)

main()
