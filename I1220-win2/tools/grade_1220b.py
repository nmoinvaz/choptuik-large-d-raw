"""#1220 second test: grade a chain-started run through h13 against the rule of I1220-win2/criteria.md sections 6-9 (written before the run).
python grade_1220b.py RUN_DIR REF_DIR [--ref_steps=h5:3,h7:2,...] [--mutate=delta|steps]
RUN_DIR: the chain-started run (jump/, rls/, rls13/, run.log); REF_DIR: today's D206.0 (rls/, rls13/, record.jsonl).
S1 |Delta_h13(run) - Delta_h13(ref)| <= ref err_sum (D 206 only), S2 outer steps per harmonic <= ref + 1, S3 both stages rc 0 and the run stopped after rls13.
Controls: K1 the D 196 h13 Delta as the reference value must fail S1; --mutate=delta (+2e-19) fails S1, --mutate=steps (+2 outer steps) fails S2."""
import json
import re
import sys

import numpy as np
from mpmath import mp, mpf

mp.dps = 60
run, ref = sys.argv[1], sys.argv[2]
mut = next((a.split("=")[1] for a in sys.argv[3:] if a.startswith("--mutate=")), "")
refsteps = next((a.split("=")[1] for a in sys.argv[3:] if a.startswith("--ref_steps=")), "")
D196 = "C:/Users/nathan/Source/raw-i1177-win2/I1177-win2/below216/D196.0/rls13/release_ls_h13_D196.0000.npz"
bad = []


def ok(name, good, text):
    print(("ok   " if good else "FAIL ") + f"{name}: {text}")
    if not good:
        bad.append(name)


def delta_of(path):
    d = np.load(path)
    return sum(mpf(float(d[k][-1])) for k in ("zh", "zl", "z2", "z3", "z4", "z5", "z6", "z7") if k in d), d


def steps_of(path):
    t = open(path, encoding="utf-8").read()
    mx = {}
    for m in re.finditer(r"^  h(\d+) outer (\d+): target \|F\|", t, re.M):
        h, k = int(m.group(1)), int(m.group(2))
        mx[h] = max(mx.get(h, -1), k)
    pend = {}
    for m in re.finditer(r"^  h(\d+) outer (\d+): target \|F\|[^\n]*?(?:the step's dDelta ([+\-0-9.e]+): released|full step's dDelta ([+\-0-9.e]+))", t, re.M):
        h, k = int(m.group(1)), int(m.group(2))
        pend.setdefault(h, {})[k] = float(m.group(3) or m.group(4))
    return {h: k + 1 for h, k in mx.items()}, pend, t


def stage_steps(base):
    a, pa, _ = steps_of(f"{base}/rls/rls.log")
    b, pb, _ = steps_of(f"{base}/rls13/rls.log")
    a.update(b)
    pa.update(pb)
    return a, pa


if "--d150" in sys.argv:
    # D 150 (criteria section 9): no full solve to compare, so S3 and S2 against the D 206 chain-started run's outer steps + 1; REF_DIR is that run
    sr, pr = stage_steps(run)
    s6, p6 = stage_steps(ref)
    slack = int(next((x.split("=")[1] for x in sys.argv[3:] if x.startswith("--slack=")), "1"))      # outer steps allowed above the reference run's (1 at D 150, 2 at D 100)
    add = 3 if mut == "steps" else 0
    ok("S2", all(sr.get(h, 99) + add <= s6[h] + slack for h in (5, 7, 9, 11, 13)), "outer steps " + ", ".join(f"h{h} {sr.get(h)}{'+' + str(add) if add else ''} (limit {s6[h] + slack})" for h in (5, 7, 9, 11, 13)))
    rl = open(f"{run}/run.log", encoding="utf-8").read()
    full = "--full" in sys.argv         # a whole run (D 100, criteria section 17): S3 asks for the "end" line instead of the stop after rls13
    s3 = bool(re.search(r"rls h5-h11 rc 0", rl)) and bool(re.search(r"rls h13 rc 0", rl)) and (bool(re.search(r"^end ", rl, re.M)) if full else "stopped after rls13" in rl)
    ok("S3", s3, "rls h5-h11 rc 0, rls h13 rc 0, " + ("end" if full else "stopped after rls13") if s3 else "a stage did not end rc 0 or the run did not " + ("end" if full else "stop after rls13"))
    print("info first outer step's first-order dDelta per stage (D 150 / D 206 chain-started): " + "; ".join(
        f"h{h} {pr.get(h, {}).get(0, float('nan')):+.3e} / {p6.get(h, {}).get(0, float('nan')):+.3e}" for h in (5, 7, 9, 11, 13)))
    print("info total dDelta per stage: " + "; ".join(f"h{h} {sum(pr.get(h, {}).values()):+.3e}" for h in (5, 7, 9, 11, 13)))
    print("failed:", ", ".join(bad) if bad else "none")
    sys.exit(1 if bad else 0)
Dr, zr = delta_of(f"{run}/rls13/release_ls_h13_D206.0000.npz")
Dt, zt = delta_of(f"{ref}/rls13/release_ls_h13_D206.0000.npz")
es = float(json.loads(open(f"{ref}/record.jsonl").read().strip().splitlines()[-1])["err_sum"])
dd = float(Dr - Dt) + (2e-19 if mut == "delta" else 0)
ok("S1", abs(dd) <= es, f"Delta_h13 chain-started {mp.nstr(Dr, 30)} - today {mp.nstr(Dt, 30)} = {dd:+.4e}; bar err_sum {es:.4e}: {abs(dd) / es:.2f} err_sum")
sr, pr = stage_steps(run)
st, pt = stage_steps(ref)
lim = {int(k.lstrip('h')): int(v) + 1 for k, v in (p.split(":") for p in refsteps.split(","))} if refsteps else {h: n + 1 for h, n in st.items()}
add = 2 if mut == "steps" else 0
ok("S2", all(sr.get(h, 99) + add <= lim[h] for h in (5, 7, 9, 11, 13)),
   "outer steps " + ", ".join(f"h{h} {sr.get(h)}{'+' + str(add) if add else ''} (limit {lim[h]}, today {st.get(h)})" for h in (5, 7, 9, 11, 13)))
rl = open(f"{run}/run.log", encoding="utf-8").read()
s3 = bool(re.search(r"rls h5-h11 rc 0", rl)) and bool(re.search(r"rls h13 rc 0", rl)) and "stopped after rls13" in rl
ok("S3", s3, "rls h5-h11 rc 0, rls h13 rc 0, stopped after rls13" if s3 else "a stage did not end rc 0 or the run did not stop after rls13")
print("info first outer step's first-order dDelta per stage (chain-started / today): " + "; ".join(
    f"h{h} {pr.get(h, {}).get(0, float('nan')):+.3e} / {pt.get(h, {}).get(0, float('nan')):+.3e}" for h in (5, 7, 9, 11, 13)))
print("info total dDelta per stage (sum of the outer steps' dDelta; chain-started / today): " + "; ".join(
    f"h{h} {sum(pr.get(h, {}).values()):+.3e} / {sum(pt.get(h, {}).values()):+.3e}" for h in (5, 7, 9, 11, 13)))
# scaled distance between the two h13 states (Delta excluded)
sys.path.insert(0, "D:/choptuik-i1177/hp")
from form_s import scale_s  # noqa: E402

M, K = 32, 5
# the parts' exact difference first (zh and zl are doubles; their float sum would round the difference away), then scaled as scale_s does
dz = (np.asarray(zr["zh"], dtype=float) - np.asarray(zt["zh"], dtype=float)) + (np.asarray(zr["zl"], dtype=float) - np.asarray(zt["zl"], dtype=float))
dz = dz + (np.asarray(zr["z2"], dtype=float) - np.asarray(zt["z2"], dtype=float))
sc = scale_s(np.ones_like(dz), 206.0, M, K)       # scale_s is affine: (v - 1) n for c's, sqrt(n) v for p's; its slope on a difference is sc - scale_s(0)
sl = scale_s(np.ones_like(dz), 206.0, M, K) - scale_s(np.zeros_like(dz), 206.0, M, K)
print(f"info scaled max |z_chain - z_today| (Delta excluded, exact parts' difference): {np.abs(dz * sl)[:-1].max():.3e}; raw {np.abs(dz)[:-1].max():.3e}")
for nm, lg in (("run", run), ("today", ref)):
    r = open(f"{lg}/run.log", encoding="utf-8").read() if nm == "run" else open(f"{lg}/run.log", encoding="utf-8").read()
    print(f"info {nm} stage times: " + " | ".join(l for l in r.splitlines() if re.match(r"^(start|ks gate|rls h5|rls h13)", l))[:300])
# control K1: D 196's h13 Delta as the comparison value must fail S1
D1, _ = delta_of(D196)
k1 = abs(float(Dr - D1)) <= es
print(f"control K1 (D 196 h13 Delta as the reference): |diff| {abs(float(Dr - D1)):.3e} vs bar {es:.3e}: {'DOES NOT FIRE' if k1 else 'FIRES'}")
print("mutation:", mut or "none")
print("failed:", ", ".join(bad) if bad else "none")
sys.exit(1 if bad or k1 else 0)
