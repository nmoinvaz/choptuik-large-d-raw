#!/usr/bin/env python3
"""The merged table of the clean-room run of the README's commands, by README section, for notes/REPRODUCTION.md (#349).

    python3 make_record_table.py OUT_ROOT  >  table.md        OUT_ROOT holds the passes' folders (results.jsonl each)

A row's verdict comes from the latest of three stages, each overriding the one before for the rows it ran:
  main   the clean clone of main 5617cb05 (parts 0 to 6: part0b, part1 .. part6, each with its pass 2 for the rows that need a kernel)
  fixes  the same rows rerun on wip/old-tasks-5 after each fix (part2_fixes_final, part3_fix, part4_fix2, part5_fix, part6_fix_*)
  record the failed and not-run rows rerun on wip/i349-record (rec/pass1, rec/pass2), and the export row on wip/i349-record2 (rec/pass3)
Prints the counts of each stage and one table per README section: id, README line, verdict on main, verdict now, the basis of
the verdict now, wall time, and the cause of a non-OK verdict or what an OK row regenerated.
"""
import json
import os
import re
import sys

root = sys.argv[1]
STAGES = [
    ("main", ["part0b", "part1", "part2", "part2_pass2", "part3", "part4", "part4_pass2", "part5", "part5_pass2", "part6", "part6_pass2"]),
    ("fixes", ["part2_fixes_final", "part3_fix", "part4_fix2", "part5_fix", "part6_fix_real", "part6_fix_full", "part6_fix_hp"]),
    ("record", ["rec/pass1", "rec/pass2", "rec/pass3"]),
]
SECTIONS = [(1, "Introduction"), (28, "The problem, prior work and what is new"), (85, "Main results"), (190, "Results"),
            (726, "How the points are computed"), (749, "Validation and controls"), (892, "Large D: what the 1/D expansion can and cannot see"),
            (1997, "Limits and open problems"), (2151, "Computations and checks"), (2181, "Reproduce")]


def load(d):
    f = os.path.join(root, d, "results.jsonl")
    if not os.path.exists(f):
        return {}
    return {json.loads(l)["id"]: json.loads(l) for l in open(f) if l.strip()}


def section(line):
    s = "Whole README"
    for a, t in SECTIONS:
        if line is not None and int(line) >= a:
            s = t
    return s


state = {}                       # id -> {stage: record}
for stage, dirs in STAGES:
    for d in dirs:
        for k, v in load(d).items():
            if v.get("verdict") == "NOT RUN" and v.get("deferred") and stage in state.get(k, {}):
                continue
            state.setdefault(k, {})[stage] = v
rows = {}
for k, st in state.items():
    last = st.get("record") or st.get("fixes") or st["main"]
    basis = "record" if "record" in st else ("fixes" if "fixes" in st else "main")
    mn = st.get("main")                                    # a row added to the script after the main pass has none
    rows[k] = dict(id=k, main=mn["verdict"] if mn else "(new row)", now=last["verdict"], basis=basis, rec=last, mainrec=mn or last)
cnt = lambda key: {v: sum(1 for r in rows.values() if r[key] == v) for v in ("OK", "FAIL", "NOT RUN", "(new row)") if any(r[key] == v for r in rows.values())}
adapted = sorted(k for k, r in rows.items() if r["now"] == "FAIL" and (r["rec"].get("fix") or {}).get("verdict") == "OK")
print(f"main: {cnt('main')} of {len(rows)} rows;  now: {cnt('now')};  FAIL as quoted, OK adapted: {len(adapted)} ({', '.join(adapted)})")
by = {}
for r in rows.values():
    line = r["rec"].get("line") or r["mainrec"].get("line")
    by.setdefault(section(line), []).append((int(line) if line is not None else 0, r))
for _, name in [(0, "Whole README")] + SECTIONS:
    if name not in by:
        continue
    print(f"\n### {name}\n")
    print("| id | README | on main | now | basis | wall | note |")
    print("|---|---|---|---|---|---|---|")
    for line, r in sorted(by[name], key=lambda t: (t[0], t[1]["id"])):
        rec = r["rec"]
        note = (rec.get("reason") or "").replace("|", "/")[:150]
        if not note and rec.get("regen"):
            diffs = [f"{a} {b}" for a, b in rec["regen"] if b and not str(b).startswith("identical")]
            if diffs:
                note = "regenerated, not as committed: " + "; ".join(diffs)[:120]
        fx = rec.get("fix")
        if fx:                                     # what the row's command needs beyond the README's words
            note += f" // adapted `{' '.join(fx['argv']).replace('{ECC}', '../ecc').replace('{PINNED}', '../raw-pinned')[:70]}` from {fx.get('cwd', '.')}/: {fx['verdict']}"
        wall = rec.get("wall")
        print(f"| `{r['id']}` | {line or ''} | {r['main']} | **{r['now']}** | {r['basis']} | {'' if wall is None else f'{wall:.0f} s'} | {note} |")
