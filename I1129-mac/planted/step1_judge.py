"""#1129, step 1 under t5's corrected bar, 1e-60 at every D (../README.md, "Step 1's bar corrected to 1e-60"). Reads
band1_join.py's and a0tail.py's JSONs; band1_join.py's own verdict line (its fixed 1e-30) is not used.
    step1_judge.py --main=BAND23.json [--a0=A0TAIL23.json] --plant=PLANT.json --ctl=CTL.json[,CTL2.json,...]
        [--bar=1e-60] [--json=OUT.json] [--mutate=bar]
Main value: PASS iff B_1 + tail <= bar, its tail bound is at most 1e-6 of B_1, and (with --a0) A_0's T(N - 1) is at most
1e-6 of B_1. Plant: read to 1% (plant_read within 0.01 of 1) and B_1 + tail > bar, so the bar fires on it. Controls:
each must FAIL the bar (B_1 + tail > bar, or no tail bound). Exit 0 iff the main value passes, the plant fires and
every control fails. --mutate=bar judges at 1e-200, below the main values here: the main check must FAIL (exit 1)."""
import sys
import json
import math


def opt(name, dflt):
    return next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{name}=")), dflt)


def tot(b):
    lb, lt = b["log10_B1"], b["log10_tail"]
    return math.inf if not math.isfinite(lt) else lb + math.log10(1 + 10 ** (lt - lb))


bar = 1e-200 if opt("mutate", "") == "bar" else float(opt("bar", "1e-60"))
lbar = math.log10(bar)
m = json.load(open(opt("main", "")))
N = m["N"]
lt_ = tot(m)
v_tail = m["log10_tail"] - m["log10_B1"] <= -6
v_a0, la0 = True, None
if opt("a0", ""):
    a = json.load(open(opt("a0", "")))
    assert a["N"] == N and abs(a["zJ"] - m["zJ"]) < 1e-12 and a["series"] == m["series"], "a0tail JSON does not match"
    la0 = a["log10_T"][N - 1]
    v_a0 = la0 - m["log10_B1"] <= -6
main_ok = lt_ <= lbar and v_tail and v_a0
print(f"bar 1e{lbar:.0f}; main {m['series']} (a {m['a']:g}, N {N}, z_J {m['zJ']:.4f}): B_1 1e{m['log10_B1']:.2f}, tail "
      f"1e{m['log10_tail']:.2f} ({'ok' if v_tail else 'VOID'})"
      + (f", A_0's T(N - 1) 1e{la0:.2f} ({la0 - m['log10_B1']:+.2f} decades: {'ok' if v_a0 else 'VOID'})" if la0 is not None
         else ", A_0 check not given") + f"; B_1 + tail 1e{lt_:.2f}: {'PASS' if main_ok else 'FAIL'}")
p = json.load(open(opt("plant", "")))
p_ok = abs(p.get("plant_read", 0) - 1) <= 0.01 and tot(p) > lbar
print(f"plant at order {p['plant']} ({p['series']}): read {p.get('plant_read', float('nan')):.6f}, B_1 + tail "
      f"1e{tot(p):.2f}: {'fires, as required' if p_ok else 'DOES NOT FIRE'}")
ctl = []
for f in [x for x in opt("ctl", "").split(",") if x]:
    c = json.load(open(f))
    fails = not (tot(c) <= lbar)
    ctl.append(dict(file=f, series=c["series"], a=c["a"], zJ=c["zJ"], log10_B1=c["log10_B1"], log10_tail=c["log10_tail"],
                    fails=fails))
    print(f"control {c['series']} (a {c['a']:g}, z_J {c['zJ']:.4f}): B_1 1e{c['log10_B1']:.2f}, tail 1e{c['log10_tail']:.2f}: "
          f"{'fails, as required' if fails else 'PASSES: the control did not fire'}")
ok = main_ok and p_ok and bool(ctl) and all(c["fails"] for c in ctl)
print("step 1:", "PASS" if ok else "FAIL")
jo = opt("json", "")
if jo:
    json.dump(dict(bar=bar, main=dict(series=m["series"], a=m["a"], N=N, log10_B1=m["log10_B1"], log10_tail=m["log10_tail"],
                                      log10_T_Nm1=la0, tail_ok=v_tail, a0_ok=v_a0, ok=main_ok),
                   plant=dict(series=p["series"], order=p["plant"], read=p.get("plant_read"), fires=p_ok), controls=ctl, ok=ok),
              open(jo, "w"), indent=1)
sys.exit(0 if ok else 1)
