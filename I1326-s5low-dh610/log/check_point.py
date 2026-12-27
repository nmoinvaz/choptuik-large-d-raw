"""check_point.py D: exit 0 when the last POINT row of D in st/p5_points.jsonl has both steps within 1e-6, a positive `leave` and GB within 16"""
import json, sys
rows = [json.loads(l) for l in open("st/p5_points.jsonl")]
p = [r for r in rows if r["D"] == sys.argv[1]][-1]
s = [json.loads(l) for l in open("st/p5.jsonl")]
q = [r for r in s if r["state"] == p["state"]][-1]
bad = [n for n, ok in (("M step", abs(p["M_step"]) <= 1e-6), ("layout step", abs(p["N_step"]) <= 1e-6), ("leave", min(q["leave"]) > 0), ("GB", max(p["GB"], q["GB"]) <= 16), ("ok", q["ok"])) if not ok]
print(f"D {p['D']} M {p['M']} N {p['N']} Delta {p['Delta']} M step {p['M_step']:+.1e} layout step {p['N_step']:+.1e} start {p['start_off']:+.1e} leave {q['leave']} GB {p['GB']} seconds {p['seconds_all']}", "FAILS: " + ", ".join(bad) if bad else "counts")
sys.exit(1 if bad else 0)
