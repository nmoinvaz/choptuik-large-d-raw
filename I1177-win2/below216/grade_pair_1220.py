"""#1220 fourth test: the two D 180.0 solves against the pass rule of I1220-win2/criteria.md section 14 (written before the runs).
python grade_pair_1220.py RAW_I1220 [--mutate=delta]
A |Delta_chain - Delta_walk| <= err_sum_chain + err_sum_walk. Control: Delta_chain moved by 3 x that sum must fail A (--mutate=delta applies it).
B1-B3 of each solve are graded by grade_below216.py (--dir=D180.0_walk / D180.0_chain)."""
import json
import sys

from mpmath import mp, mpf

mp.dps = 80
raw = sys.argv[1]
mut = next((a.split("=")[1] for a in sys.argv[2:] if a.startswith("--mutate=")), "")


def rec(name):
    r = json.loads(open(f"{raw}/{name}/record.jsonl").read().strip().splitlines()[-1])
    with mp.workprec(1200):
        d = mp.fsum(mp.mpf(float(p)) for p in r["Delta_parts"])
    return mpf(d), float(r["err_sum"])


dw, ew = rec("D180.0_walk")
dc, ec = rec("D180.0_chain")
bar = ec + ew
dc2 = dc + (3 * bar if mut == "delta" else 0)
diff = float(dc2 - dw)
ok = abs(diff) <= bar
print(f"Delta walk  {mp.nstr(dw, 32)} err_sum {ew:.3e}")
print(f"Delta chain {mp.nstr(dc, 32)} err_sum {ec:.3e}")
print(f"{'ok  ' if ok else 'FAIL'} A: |chain - walk| {abs(diff):.3e} vs bar {bar:.3e} = {abs(diff) / bar:.4f} of the bar (chain - walk {diff:+.3e}); mutation: {mut or 'none'}")
sys.exit(0 if ok else 1)
