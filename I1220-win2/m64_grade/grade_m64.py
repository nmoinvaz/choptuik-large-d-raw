"""Grade one D of the M 64 rerun of the six B3 failures against the rules posted before the run (#1220).
python grade_m64.py M64DIR OLDDIR DELTA_ALL_CSV D [--mutate=m32]
M64DIR: the M 64 run's folder (record.jsonl, run.log, tail/); OLDDIR: the M 48 run's folder (I1220-win2/D<D>_chain);
DELTA_ALL_CSV: hp/data/delta_all.csv with the chain_fit row of D. Exit 0 when R1 to R5 hold.
R1 tail and k* rc 0, run ends "end"; R2 final od max|F| <= 1e-48; R3 |Delta(M 64) - Delta(M 48)| <= (M 32 to 48 shift) / 10;
R4 err_sum <= 1e-19; R5 |Delta(M 64) - chain_fit Delta| <= its err. Also checks that the record's err_xcheck_M is that shift.
--mutate=m32 takes Delta(M 48) to be the M 32 h13 state's Delta (the first line of OLDDIR/tail/rls.log), so R3 must fail.
It differs from the final Delta by the h15-h25 releases too, so it is a weak control; --mutate=shift moves Delta(M 48) by the
M 32 to 48 shift itself (an M 64 solve that moved as much as M 48 did), and R3 must fail."""
import csv
import json
import re
import sys

from mpmath import mp, mpf

mp.dps = 60
new, old, table, D = sys.argv[1:5]
mut = next((a.split("=")[1] for a in sys.argv[5:] if a.startswith("--mutate=")), "")
last = lambda p: [json.loads(x) for x in open(p, encoding="utf-8") if x.strip()][-1]
rn, ro = last(f"{new}/record.jsonl"), last(f"{old}/record.jsonl")
d64, d48 = mpf(rn["Delta"]), mpf(ro["Delta"])
if mut == "m32":
    first = open(f"{old}/tail/rls.log", encoding="utf-8").readline()
    d48 = mpf(re.search(r"Delta ([0-9.]+)", first).group(1))
if mut == "shift":
    d48 += mpf(ro["err_xcheck_M"])
row = next(r for r in csv.DictReader(open(table, newline="")) if r["kind"] == "chain_fit" and mpf(r["D"]) == mpf(D))
bad = []


def ok(name, good, text):
    print(("ok   " if good else "FAIL ") + f"{name}: {text}")
    if not good:
        bad.append(name)


log = open(f"{new}/run.log", encoding="utf-8").read()
r1 = all(re.search(p, log, re.M) for p in (r"^tail rc 0", r"^kstar rc 0", r"^end "))
ok("R1", r1, "tail rc 0, kstar rc 0, end" if r1 else "run.log lacks tail rc 0, kstar rc 0 or end")
F = float(rn.get("F_final") or rn.get("F_solve"))
ok("R2", F <= 1e-48, f"F_final {F:.3e} (od)")
sh, m32 = abs(d64 - d48), float(ro["err_xcheck_M"])
ok("R3", sh <= m32 / 10, f"|Delta(M 64) - Delta(M 48)| {float(sh):.3e} vs M 32 to 48 shift / 10 = {m32 / 10:.3e} (ratio {float(sh) / m32:.2e})")
xm = float(rn.get("err_xcheck_M") or 0)
ok("Rx", mut in ("m32", "shift") or abs(xm - float(sh)) <= 1e-4 * float(sh) + 1e-40, f"record's err_xcheck_M {xm:.4e} vs the shift {float(sh):.4e}")
es = float(rn["err_sum"])
ok("R4", es <= 1e-19, f"err_sum {es:.3e} vs 1e-19 (err_resid {float(rn['err_resid']):.2e}, err_tail {float(rn['err_tail']):.2e})")
dc = abs(d64 - mpf(row["Delta"]))
ok("R5", dc <= mpf(row["err"]), f"|Delta(M 64) - chain_fit| {float(dc):.3e} vs its err {row['err']} = {float(dc / mpf(row['err'])):.3f} of it")
print(f"D {D}: Delta(M 64) {rn['Delta']}, Delta(M 64) - Delta(M 48) {mp.nstr(d64 - d48, 5)}")
print("failed:", ", ".join(bad) if bad else "none")
sys.exit(1 if bad else 0)
