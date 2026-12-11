"""Order (k5): sigma_1..4, median k/M of the weakest vector, Delta amplitudes, and the smallest sigma whose vector has Delta amplitude
> 1e-3, for the stored runs of D 3.0220 (M 192, 256, 320 from the M 320 state; M 384; k5's M 256, 320 cut from (a)).
python k5_report.py   (reads out/weak/*.json)"""
import json, math
rows = [("M192 cut(b)", "rn_q_D3.0220_M192"), ("M256 cut(b)", "rn_q_D3.0220_M256"), ("M320 (b)", "rn_mq_D3.0220_M320"),
        ("M384 (a)", "rn_conv_D3.0220_M384"), ("M384 (c)", "rn_seed_D3.0220_M384"),
        ("M256 cut(a)", "k5_a_D3.0220_M256"), ("M320 cut(a)", "k5_a_D3.0220_M320")]
for lab, f in rows:
    try: j = json.load(open(f"out/weak/{f}.json"))
    except FileNotFoundError: print(lab, "missing"); continue
    M = j["M"]; w = j["where"]; s = j["sigma_exact"]
    amp = [math.sqrt(x["sections"]["Delta"]) for x in w]
    big = [(s[i], i, amp[i]) for i in range(len(w)) if amp[i] > 1e-3]
    print(f"{lab:12s} |F| {j['F_2']:.1e} sig1-4 " + " ".join(f"{v:.3e}" for v in s[:4]) + f"  k50/M {w[0]['centre_k_quantiles_10_50_90'][1]/M:.3f}"
          f"  Delta amp v0 {amp[0]:.1e} max8 {max(amp):.1e}  >1e-3: {min(big)[:3] if big else 'none'}  ctrl {all(j['controls'].values())} wall {j['wall_s']:.0f}")
