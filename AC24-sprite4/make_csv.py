"""Collect the eps_n of the two systems (and the prefactor rows) into ~/outac24/eps_n.csv.
  python3 make_csv.py bgp.json [normal.json ...]   (rows are appended in the order given; prefactor rows come from fit_eps_laws)"""
import csv, json, sys, os
sys.path.insert(0, os.path.expanduser("~/wac24/solver/harmony/stokes"))
rows = []
for path in sys.argv[1:]:
    d = json.load(open(path))
    if "gamma" in d:
        for r in d["roots"]:
            rows.append(dict(row_type="root", system="bgp", parameter="gamma=" + d["gamma"], n=r["n"], eps_n=r["B"]["eps"], eps_n_other_run=r["A"]["eps"],
                             digits_agree=round(r["digits_agree"], 1), bits_run_A=r["A"]["prec"], bits_run_B=r["B"]["prec"],
                             note=f"theta_n - n pi = {r['theta_minus_n_pi']:.8f}, theta = alpha/eps"))
    else:
        for r in sorted(d["roots"], key=lambda r: r["k"]):
            rows.append(dict(row_type="root", system="normal_form", parameter="v''=2v+2vw, w''=-eps w-v^2", n=r["k"], eps_n=r["B"]["eps"], eps_n_other_run=r["A"]["eps"],
                             digits_agree=round(r["digits_agree"], 1), bits_run_A=r["A"]["prec"], bits_run_B=r["B"]["prec"],
                             note=f"centre at t={r['B']['t_centre']:.6f} v={r['B']['v_centre']:.6f} w={r['B']['w_centre']:.6f}"))
extra = os.path.expanduser("~/outac24/prefactors.csv")
fields = ["row_type", "system", "parameter", "n", "eps_n", "eps_n_other_run", "digits_agree", "bits_run_A", "bits_run_B", "note"]
with open(os.path.expanduser("~/outac24/eps_n.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for r in rows:
        w.writerow(r)
    if os.path.exists(extra):
        for r in csv.DictReader(open(extra)):
            w.writerow({k: r.get(k, "") for k in fields})
print(len(rows), "root rows written")
