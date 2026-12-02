#!/usr/bin/env python3
"""The #1150 verdict per D from nec_angle.py's records: nec_angle.csv (the issue's columns), nec_angle_detail.csv and a
markdown table. Exit 1 if a control does not fire or the record fails its pass criterion.

Per D the state of record and a second state (the resolution change, named per row). Criteria (nec_angle.py, fixed
before the run): tol = 3 alpha_err + 1e-13 with alpha_err = max(|node-drop change|, |resolution change|);
    pass         |alpha_vertex - alpha(D)| <= tol
    D + 0.1      fires when |alpha_vertex - alpha(D + 0.1)| > tol
    flip3        fires when the zero count changes or |alpha_flip - alpha| > tol
    mutate=rec   fires when the series match exceeds 1e-12 (the unmutated match must be <= 1e-12 for form A states)
Usage: python3 nec_report.py DIR   (runs.jsonl, flip3.jsonl, mutate_rec.jsonl)
"""
import csv
import json
import os
import sys

ROWS = [  # (state of record, second state, what changes between them); file names as fetched, raw paths below
    ("I945-win2_leg_states_lowD343_D3.043150_M384.npz", "I945-win2_leg_states_lowD343_D3.043150_M320.npz", "M 384 vs 320"),
    ("T39-win_hp_data_lowD_states_lowDvh_D3.5000_M128.npz", "T35-win_hp_data_lowD_states_lowDvh_D3.5000_M80.npz",
     "M 128 vs 80"),
    ("T45-win_hp_data_lowD_states_d4hm15_D4.0000_M192.npz", "T45-win_hp_data_lowD_states_d4hm15_D4.0000_M128.npz",
     "M 192 vs 128"),
    ("T79-win_m64_D5.0000.npz", "T79-win_down_D5.0000.npz", "M 64 vs 48"),
    ("T79-win_m64_D8.0000.npz", "T79-win_down_D8.0000.npz", "M 64 vs 48"),
    ("I254-mac_states_up2_D20.0437_M48.npz", "I1088-mac-a_form_s_states_s_D20.0437.npz", "M 48 (form A) vs 32 (form S)"),
    ("I254-mac_states_up7_D40.0201_M48_kf13.npz", None, ""),
    ("T138-win2_chain_anm_pin3_D85.0000.npz", None, ""),
    ("I1098-mac-a_ladder_records_D250_release_ls_h31_D250.0000.npz", "I1088-mac-a_form_s_j250_held_jump_s_D250.0000.npz",
     "horizon order ks 422 vs 257 (M 32 both)"),
    ("I1098-mac-a_ladder_records_D1000_release_ls_h31_D1000.0000.npz",
     "I1098-dh610_budget1000_base_release_ls_h13_D1000.0000.npz", "M 48 vs 32"),
]
RAW = {
    "I945-win2_leg_states_": "I945-win2/leg/states/", "T39-win_hp_data_lowD_states_": "T39-win/hp/data/lowD_states/",
    "T35-win_hp_data_lowD_states_": "T35-win/hp/data/lowD_states/", "T45-win_hp_data_lowD_states_":
    "T45-win/hp/data/lowD_states/", "T79-win_": "T79-win/", "I254-mac_states_": "I254-mac/states/",
    "I1088-mac-a_form_s_states_": "I1088-mac-a/form_s/states/", "T138-win2_chain_": "T138-win2/chain/",
    "I1098-mac-a_ladder_records_D250_": "I1098-mac-a/ladder_records/D250/",
    "I1098-mac-a_ladder_records_D1000_": "I1098-mac-a/ladder_records/D1000/",
    "I1088-mac-a_form_s_j250_held_": "I1088-mac-a/form_s/j250_held/", "I1098-dh610_budget1000_base_":
    "I1098-dh610/budget1000/base/",
}


def raw(name):
    for k, v in RAW.items():
        if name.startswith(k):
            return v + name[len(k):]
    raise KeyError(name)


def main(d):
    rd = lambda f: {r["state"]: r for r in map(json.loads, open(os.path.join(d, f)))}
    runs, flips, muts = rd("runs.jsonl"), rd("flip3.jsonl"), rd("mutate_rec.jsonl")
    ok = True
    out, det = [], []
    print("| D | M | alpha measured | alpha_err (kind) | alpha formula | diff | diff/err | alpha lines | zeros | "
          "min rel v1' | min rel extremum | radius est / x0 | centre tail | series match | D+0.1 | flip3 | rec |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for rec, alt, kind in ROWS:
        r = runs[rec]
        a = r["alpha"]
        nd = r["node_drop"]
        res = abs(a - runs[alt]["alpha"]) if alt else 0.0
        err = max(nd, res)
        ekind = "node drop" if nd >= res else f"resolution, {kind}"
        tol = 3 * err + 1e-13
        diff = a - r["alpha_formula"]
        passed = abs(diff) <= tol
        c_d = abs(a - r["alpha_formula_D+0.1"]) > tol
        f = flips[rec]
        c_f = f["zeros"] != r["zeros"] or abs(f["alpha"] - a) > tol
        m = muts[rec]
        c_m = m["series_match"] > 1e-12
        okm = r["series_match"] <= 1e-12 or r["form"] == "S"
        ok &= passed and c_d and c_f and c_m and okm
        out.append(dict(D=r["D"], M=r["M"], alpha_measured=f"{a:.15g}", alpha_err=f"{err:.2e}",
                        alpha_formula=f"{r['alpha_formula']:.15g}", diff=f"{diff:+.2e}", zeros_per_period=r["zeros"],
                        min_rel_v1prime=f"{r['min_rel_v1prime']:.4g}", centre_tail=f"{r['centre_tail']:.1e}",
                        state=raw(rec)))
        det.append(dict(D=r["D"], M=r["M"], form=r["form"], kc=r["kc"], nodes_used=" ".join(f"{x:g}" for x in r["nodes"][:4]),
                        alpha_vertex=f"{a:.15g}", node_drop=f"{nd:.2e}", resolution_change=f"{res:.2e}" if alt else "",
                        resolution_kind=kind, err_kind=ekind, alpha_lines=f"{r['alpha_lines']:.15g}",
                        lines_node_drop=f"{abs(r['vertices'][0]['lines_node_drop']):.2e}",
                        alpha_formula_Dp01=f"{r['alpha_formula_D+0.1']:.15g}", pass_=passed, control_Dp01_fires=c_d,
                        flip3_zeros=f["zeros"], flip3_alpha=f"{f['alpha']:.6g}", control_flip3_fires=c_f,
                        series_match=f"{r['series_match']:.1e}", rec_mutated_match=f"{m['series_match']:.1e}",
                        control_rec_fires=c_m, radius_est=f"{r['radius_est']:.3g}",
                        min_rel_extremum=f"{r['min_rel_extremum']:.3g}", alpha_spread_over_zeros=f"{r['alpha_spread_over_zeros']:.1e}",
                        Delta=f"{r['Delta']:.16g}", state=raw(rec), second_state=raw(alt) if alt else ""))
        fl = f"{f['zeros']} zeros" if f["zeros"] != r["zeros"] else f"alpha {f['alpha']:.4g}"
        print(f"| {r['D']:g} | {r['M']} | {a:.12g} | {err:.1e} ({ekind}) | {r['alpha_formula']:.12g} | {diff:+.1e} | "
              f"{abs(diff) / err:.2f} | {r['alpha_lines']:.12g} | {r['zeros']} | {r['min_rel_v1prime']:.3g} | "
              f"{r['min_rel_extremum']:.3g} | {r['radius_est']:.2g} / {r['nodes'][0]:g} | {r['centre_tail']:.0e} | "
              f"{r['series_match']:.0e} | {'fires' if c_d else 'NO'} | {fl}, {'fires' if c_f else 'NO'} | "
              f"{'fires' if c_m else 'NO'} |")
    for name, rows in (("nec_angle.csv", out), ("nec_angle_detail.csv", det)):
        with open(os.path.join(d, name), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    print("\nall pass, every control fires" if ok else "\nFAIL: a row fails or a control does not fire")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
