# s6_mock.py: pinned_rows, direct_err and the weak-pivot / extrapolation terms on planted inputs (raw data is not on win2)
import os
import sys

sys.path.insert(0, 'D:/choptuik-i1178g/hp')
os.chdir('D:/choptuik-i1178g/hp')
import export_delta_all as e
import err_classes
from mpmath import mp

mp.dps = 40
e.RAW = 'D:/choptuik-large-d-raw-743p'

# pinned rows: pin 7 (main) and pin 5 (other) share waypoints 80.0 and 80.1; 80.2 only pin 7; a quad-double row at 81.0
def rec(D, v, pin=7):
    return {"D": D, "pin": pin, "Delta_full1": v, "Delta_full1_lo": 0.0}
RECS = {"a/pin7.jsonl": [rec(80.0, 1.5), rec(80.1, 1.5001), rec(80.2, 1.5002), rec(80.3, 1.5003)],
        "a/pin5.jsonl": [rec(80.0, 1.5 + 2e-9, 5), rec(80.1, 1.5001 + 4e-9, 5), rec(80.3, 1.5003 + 3e-9, 5)]}
e.records = lambda f: RECS.get(f, [])
e.PINNED = ((("a/pin7.jsonl",), ("a/pin5.jsonl",), "pins"),)
e.pinned_state = lambda f, r: ""
e.pinned_qd = lambda: {81.0: [(7, mp.mpf("1.6"), "q/pin7.jsonl", {"D": 81.0, "state": "x.npz"}),
                              (5, mp.mpf("1.6") + mp.mpf("5e-30"), "q/pin5.jsonl", {"D": 81.0, "state": "x.npz"})]}
e.kf21_rows.moves = lambda: {81.0: 5e-23}
rows = e.pinned_rows(79.0)
for r in rows:
    r["D"] = str(r["D"])
    r.update(e.err_columns(r))
    print(r["D"], r["kind"], r["err"], r["err_kind"], r["err_rule"], r["err_class"], r["err_terms"])
print("pinned:", err_classes.check_columns(rows, e.REGISTRY) or "C10-C12 pass")

# direct_err: a ladder record, a full record with a NaN term, a held record with no estimate
lad = dict(D_str="250.0", method="ladder", err_sum=2.7e-25, err_resid=1.8e-26, err_tail=2.1e-25, err_xcheck_M=4.8e-26,
           err_xcheck_horizon=None, err_xcheck_machine=None, err_xcheck_kernel=None, err_steps=0.0, err_ks=None, err_kc=None,
           err_kt=None, err_arith=1e-30)
full = dict(D_str="260.0", system="full", delta_bound_first_order=3e-20, disc={"kc+20": {"dDelta_bound": 1e-21}},
            released_from=None)
held = dict(D_str="270.0", system="held")
none = dict(D_str="280.0", system="full", delta_bound_first_order=float("nan"))
drows = []
for r in (lad, full, held, none):
    err, ek = e.direct_err(r, "x:1", [("x:1", r)])
    t, rule, miss = e.DIRECT_TERMS.get(r["D_str"], (None, "max", []))
    row = dict(D=r["D_str"], kind="direct", err=err, err_kind=ek, _terms=t or None, _rule=rule, _missing=miss)
    row.update(e.err_columns(row))
    drows.append(row)
    print(row["D"], row["err"], row["err_kind"], "|", row["err_class"], row["err_rule"], row["err_terms"][:140])
print("direct:", err_classes.check_columns(drows, e.REGISTRY) or "C10-C12 pass")

# chain rows: fits terms with one missing fit, then extrapolation and weak pivot rows past the frontier
import math
crow = []
for i in range(10):
    D = 240.0 + i
    t = {"runs": 1e-12, "projector": 5e-13, "fits d6": 2e-12 * math.exp(0.05 * i)}
    ek = max(t, key=t.get)
    miss = []
    if i == 4:
        ek += " one-sided"
        miss = ["fits d10"]
    crow.append(dict(D=repr(D), kind="chain_fit", err=f"{t[ek.removesuffix(' one-sided')]:.1e}", err_kind=ek, state=f"s{i}",
                     _terms=dict(t), _rule="max", _missing=miss))
for D in (251.0, 252.0, 260.0):
    crow.append(dict(D=repr(D), kind="chain_fit", err="", err_kind="", state=f"s{D}", _terms=None, _rule="max", _missing=[]))
e.extrapolate_fits(crow)
e.weak_pivot(crow, {round(251.0, 6): 1e-3, round(252.0, 6): 1e-1, round(260.0, 6): 2e-5})
for r in crow:
    r.update(e.err_columns(r))
print("chain:", err_classes.check_columns(crow, e.REGISTRY) or "C10-C12 pass")
for r in crow[-5:]:
    print(r["D"], r["err"], r["err_kind"], r["err_class"], r["err_terms"][:150])
