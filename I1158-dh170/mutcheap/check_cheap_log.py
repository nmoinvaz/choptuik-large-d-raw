#!/usr/bin/env python3
"""check_cheap_log.py LOG MUTATIONS_M_PY [--json=mutations_M.json]

Exit 0 only if LOG is a complete, passing console output of `mutations_M.py` (the CHEAP entries): the entry names are CHEAP's
in order, each line's verdict (OK or MISMATCH) agrees with its expected word and exit code by the rule of mutations_M.run
(caught and passes: exit 0; fails: exit not 0), every verdict is OK, and the last line is "ALL VERDICTS AS EXPECTED: True".
With --json, each entry's expected word and exit code also equal the stored JSON's.
"""
import importlib.util
import json
import re
import sys

log, src = sys.argv[1], sys.argv[2]
js = next((a.split("=", 1)[1] for a in sys.argv[3:] if a.startswith("--json=")), None)
spec = importlib.util.spec_from_file_location("mutations_M", src)
mm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mm)
want = [(t[0], t[2]) for t in mm.CHEAP]
LINE = re.compile(r"^(\S+)\s+expected (\S+)\s+exit (\d+): (OK|MISMATCH)\s+\(([\d.]+) s\)")
lines = [ln.rstrip("\n") for ln in open(log, encoding="utf-8")]
rows, bad = [], []
for ln in lines:
    m = LINE.match(ln)
    if m:
        rows.append((m.group(1), m.group(2), int(m.group(3)), m.group(4)))
if [r[0] for r in rows] != [n for n, _ in want]:
    bad.append(f"entry names {[r[0] for r in rows]} differ from CHEAP's {[n for n, _ in want]}")
stored = {r["name"]: r for r in json.load(open(js))} if js else {}
for name, expect, code, tag in rows:
    exp_want = dict(want).get(name)
    ok = code != 0 if expect == "fails" else code == 0
    if expect != exp_want:
        bad.append(f"{name}: expected word {expect} but CHEAP says {exp_want}")
    if (tag == "OK") != ok:
        bad.append(f"{name}: tag {tag} disagrees with expected {expect} and exit {code}")
    if tag != "OK":
        bad.append(f"{name}: {tag} (expected {expect}, exit {code})")
    if js and name in stored and (stored[name]["expected"], stored[name]["exit"]) != (expect, code):
        bad.append(f"{name}: JSON has expected {stored[name]['expected']} exit {stored[name]['exit']}")
if not lines or lines[-1].strip() != "ALL VERDICTS AS EXPECTED: True":
    bad.append(f"last line is {lines[-1].strip() if lines else '(empty)'!r}, not 'ALL VERDICTS AS EXPECTED: True'")
print(f"{log}: {len(rows)} entries, {sum(r[3] == 'OK' for r in rows)} OK")
for b in bad:
    print("  FAIL:", b)
print("PASS" if not bad else f"FAIL ({len(bad)} problems)")
sys.exit(1 if bad else 0)
