#!/usr/bin/env python3
"""make_table.py: findings_table.md, the 34 files with the three runs' status against the stored file and the cause. Reads
checks/three_way.tsv (three_way.py). The cause strings are this batch's own reading of the numbers; the numbers come from the table."""
import csv
import os

L = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(L, "checks", "three_way.tsv"), encoding="utf-8"), delimiter="\t"))
BOXN = "stored run stops at arc step 650 (3e-11) or 800 (1e-12a, 1e-12b) of 863 (new: arc to its end, then the real leg); three new report lines `leg: N steps rejected` shift the line-by-line comparison of every run at main, so its 0.5 to 1 is not the numeric size, the matched lines below are"
CAUSE = {
    "b3_outer_M3_K100.log": "E: no result digit in it (order, run time), structural controls fire",
    "b3_outer_M3_K100.json": "E: bit-identical at --prec=512 in all three runs",
    "trunc_hier_M5.log": "E",
    "trunc_hier_M5_cut.log": "E: every stored line is in the new log",
    "trunc_hier_M5_K13_J500_w1.0000.json": "K: one new key, `dps`; the other 41 leaves are equal",
    "lemma6b1_runs/rows.log": "E: 11 rows, 171 lines",
    "lemmas_M_runs/cover_M3_ray.log": "E",
    "lemmas_M_runs/cover_M3_ray_h1e-8.log": "E",
    "lemma6b1_runs_M3/ray.json": "L: flint 242 more leaves than numpy mode (start sets, radii of the legs 1e-7); numpy mode = 4d24b2c6",
    "lemma6b1_runs_M3/ray_partial.json": "L: as ray.json",
    "lemma6b1_runs_M3/ray_h1e-8.json": "L: as ray.json",
    "lemma6b1_runs_M3/ray_partial_h1e-8.json": "L: as ray.json",
    "lemmas_M_runs/cover_M3_row11.log": "P: stored stops after disc 6 (1090 s); its 7 lines are equal to the printed digits; new: disc 7 fails, then RuntimeError (step size underflow), exit 1",
    "lemmas_M_runs/cover_M3_row11_h1e-9_hullrestart.log": "P: same run as cover_M3_row11.log",
    "lemmas_M_runs/cover_M3_row11_h1e-8_hullrestart.log": "P: as cover_M3_row11.log, at h = 1e-8",
    "lemmas_M_runs/cover_M3_cert_ray.log": "R: stored is a resumed run (row 6, set radius 7.49e-09 reloaded, radii +1%); the new log equals dh370's F3 log line for line",
    "lemmas_M_runs/cover_M3_cert_row11.log": "R: row 11 starts from the stored ray.json (resumed); radii 5.1e-07 against 5.0e-07; equals F3's row 11 line for line",
    "logs/A_M_box_M5_1e-12a.log": "P+L: " + BOXN + "; t, h, state radius equal on 116 of 116 lines; derivative radius equal on 73, max 13% (numpy mode 1.8%)",
    "logs/A_M_box_M5_1e-12b.log": "P+L: as 1e-12a; state radius 115 of 116 equal (one line 0.16%, flint only)",
    "logs/A_M_box_M5_3e-11.log": "P+L: " + BOXN + "; 110 lines; state radius 109 equal (one line 0.77%, numpy mode 0.37%); derivative radius equal on 74, max 9.6% (numpy 71, 4.9%)",
    "logs/A_M2_box_M5_1e-10_mut_w0.log": "L: stored run complete (122 progress lines; the three new `steps rejected` lines shift the line comparison); V(X) radius equal on 122 of 122; V0 radius equal on 89, max 10%; W radius on 70, max 12% (numpy: 100, 9.4%; 72, 5.8%)",
    "logs/A_M2_box_M5_1e-10_mut_chart.log": "L: as w0; V0 89, max 10%; W 67, max 9.8% (numpy: V(X) 121 of 122, V0 100, W 67 max 19%)",
    "logs/A_M2_d2check_M5_1e-10_mut_w0.log": "L: midpoint form fails (exit 1), as the stored log says; ratio 0.152 stored, 0.159 new",
    "logs/A_M2_d2check_M5_1e-10_mut_chart.log": "L: midpoint form fails (exit 1), as stored",
    "logs/A_M2_d2mid_M5_1e-10_mut_w0.log": "L: enclosure digits; verdict lines unchanged",
    "logs/A_M2_d2mid_M5_1e-10_mut_chart.log": "L: as w0",
    "logs/A_M2_krawczyk_M5_1e-10_mut_w0.log": "L: interval endpoints in the 13th digit (radius 5.58e-13 against 5.44e-13); verdict unchanged",
    "logs/A_M2_krawczyk_M5_1e-10_mut_chart.log": "L: as w0",
}
PIL = "L+K: new keys lohner_order, x_box; enclosure radii and rho6a move; numpy mode = 4d24b2c6"
for f in ("lemmas_M_runs/lemma6a_pilot_M3_xi0.2.log", "lemmas_M_runs/lemma6a_pilot_M3_xi0.2.json", "lemmas_M_runs/lemma6a_pilot_M3_B.json",
          "lemmas_M_runs/lemma6a_pilot_M3_xi0.3.log", "lemmas_M_runs/lemma6a_pilot_M3_xi0.3_phat.log", "lemmas_M_runs/lemma6a_pilot_M3_xi0.3_phat.json"):
    CAUSE[f] = PIL if f.endswith(".json") and "_B" not in f else "L: " + ("B matrix: 724 of 733 leaves differ in flint mode, 728 in numpy mode; numpy mode = 4d24b2c6" if "_B" in f else "lines of the pilot's printout; verdict lines unchanged; numpy mode = 4d24b2c6")
out = ["| file | main, flint | 4d24b2c6 | main, `--la=numpy` | cause |", "|---|---|---|---|---|"]
for r in rows:
    out.append(f"| `{r['file']}` | {r['vs_stored_main']} | {r['vs_stored_old']} | {r['vs_stored_la_np']} | {CAUSE[r['file']]} |")
open(os.path.join(L, "findings_table.md"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print(len(rows), "rows;", sum(1 for r in rows if r["file"] not in CAUSE), "without cause")
