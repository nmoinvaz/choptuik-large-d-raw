"""Real fixed-fit coefficient c2 against the planted-null (c0 = 0) mean c2 of the same cell, from gamma_real.csv and
gamma_planted.jsonl, and the real z = c/SE_res against the planted-null mean z. Reading aid for the S5 post; no pass
criteria. Usage: compare_real_planted.py [dir]"""
import csv, json, os, sys
import numpy as np
d = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
real = list(csv.DictReader(open(os.path.join(d, "gamma_real.csv"))))
null = {}
for line in open(os.path.join(d, "gamma_planted.jsonl")):
    r = json.loads(line)
    q, c0, seed = r["key"].split("|")
    if c0 != "0":
        continue
    for cell, f in r["fits"].items():
        lo, k = cell.split(",")
        null.setdefault((q, lo, k), []).append((f["c2"], f["c2_res"]))
print("q,lo,k,informative,c_real,c_null_mean,c_null_sd,c_real_over_null,z_real,z_null_mean,se_res_real,se_res_null,"
      "rms_fixed_no_real")
rat, rows, pull = [], [], []
for r in real:
    n = np.array(null[(r["q"], str(int(float(r["lo"]))), str(int(float(r["k"]))))])
    cm, cs, se_n = n[:, 0].mean(), n[:, 0].std(ddof=1), n[:, 1].mean()
    c, se = float(r["c_fixed"]), float(r["c_fixed_se_res"])
    rat.append(c / cm)
    pull.append((c - cm) / cs)
    rows.append(r)
    print(",".join(str(x) for x in (r["q"], r["lo"], r["k"], r["informative"], f"{c:.4e}", f"{cm:.4e}", f"{cs:.2e}",
                                    f"{c / cm:.3f}", f"{(c - cm) / cs:.1f}", f"{c / se:.1f}", f"{cm / se_n:.1f}", f"{se:.2e}", f"{se_n:.2e}",
                                    f"{float(r['rms_fixed_no']):.2e}")))
ok = [i for i, x in enumerate(rat) if abs(x - 1) <= 0.1]
print(f"cells {len(rat)}; real c within 10% of the planted-null mean c in {len(ok)}; "
      f"z_real min {min(float(r['z_fixed']) for r in rows):.1f}, max {max(float(r['z_fixed']) for r in rows):.1f}")
print("pull = (c_real - c_null_mean) / c_null_sd, the planted-null sd of c over 20 seeds at noise 1e-12")
print("outside 10%: (q, lo, k, ratio, pull)", [(rows[i]["q"], rows[i]["lo"], rows[i]["k"], f"{rat[i]:.3f}", f"{pull[i]:.1f}") for i in range(len(rat)) if i not in ok])
# change of the fixed-lambda_inf extrapolation from adding the column, against README's 1.3e-6 spread over fit choices
SPREAD = 1.3e-6
print("dgamma change from adding the column (fixed lambda_inf = 2), README spread over fit choices", SPREAD)
for q in ("1/3", "2/3"):
    rr = [r for r in real if r["q"] == q]
    for col in ("dgam68", "dgam98", "dgam998"):
        v = [(abs(float(r[col])), r["lo"], r["k"]) for r in rr]
        big = [x for x in v if x[0] > SPREAD]
        print(f"q {q} {col}: max |d| {max(v)[0]:.2e} at lo {max(v)[1]} k {max(v)[2]}; cells above the spread: {len(big)} of {len(v)}")
    r = [r for r in rr if r["informative"] == "True"][0]
    print(f"q {q} informative cell (30, 8): dgam68 {float(r['dgam68']):.2e}, dgam98 {float(r['dgam98']):.2e}, "
          f"dgam998 {float(r['dgam998']):.2e}")
