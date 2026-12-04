"""mk_groups.py [audit.tsv]: groups the `differs` and `not reproducible` rows of the audit table by cause and prints
the files of each group (-v) or a count check. Exits non-zero if a row has no group or two."""
import csv
import re
import sys

path = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else "audit.tsv"
rows = list(csv.DictReader(open(path), delimiter="\t"))

GROUPS = [
    ("b7 chain", r"^(b7_box\.|b7_adjoint|b7_checks|validated_int_krawczyk_1e-9)"),
    ("cover radii", r"^(lemma6b1_check_1e-9\.json|lemma6b1_runs/control\.log|lemmas_M_runs/probe_M3_row11_1e-3\.log|"
                    r"lemmas_M_runs/c1check_M3_cert\.log)$"),
    ("M chain", r"^logs/(A_M2_diag1_|A_M_m1|A_M_controls_|A_M_recheck_|entire_cert_rig_K)"),
    ("float64 inverse", r"^logs/A_M2_structure_"),
    ("roundoff", r"^(b3_crosscheck|b8m_numcheck|b8m_lc_numcheck|lemmas_M_runs/check_m1\.log|lemmas_M_runs/zero_M|"
                 r"logs/A_M_crosscheck_M3)"),
    ("last digits", r"^(b5_label\.json|lemma6_sector_1e-9\.json|b8m_lc_K4\.|logs/entire_cert_omega_real\.json|"
                    r"b5_bounds_k0\.3_Z0\.0085\.json)"),
    ("script changed", r"^(logs/A_M2_selftest|trunc_hier_M[13]_|lemmas_M_runs/(lemma6_sector_M|fixed_point_guards|"
                       r"arc_diagnostic|probe_M3\.log|estimate_M3))"),
    ("N 94 or 95", r"^logs/start_cover_M3_1e-9\.log$"),
    ("F3 only", r"^lemmas_M_runs/(mutations_M\.json|mutations_cheap\.log|lemma6a_M3_cert\.log)$"),
    ("command not recovered", r"^(data/A_M_refine_M3_a\.json|logs/A_M_refine_M3_a|logs/A_M_refine_M3_[bc]|"
                              r"logs/A_M_refine_M5_|logs/A_M_plan_M|b3_ball_radii|b3_roottest_M3_x1)"),
    ("corrector steps", r"^lemmas_M_runs/hier_M3_zero\.log$"),
]

by = {g: [] for g, _ in GROUPS}
bad = 0
for r in rows:
    # `inventory` rows that differ from F3 are carried in the F3-only group
    f = r["file"]
    hit_f3 = r["status"] == "inventory" and "differs" in r["note"]
    if r["status"] not in ("differs", "not reproducible") and not hit_f3 and f not in (
            "lemmas_M_runs/mutations_cheap.log", "lemmas_M_runs/lemma6a_M3_cert.log"):
        continue
    g = [n for n, p in GROUPS if re.search(p, f)]
    if len(g) != 1:
        print("GROUP", len(g), f, r["status"], file=sys.stderr)
        bad += 1
        continue
    by[g[0]].append(f)
for g, fs in by.items():
    print(len(fs), g, *(["\n  " + f for f in fs] if "-v" in sys.argv else []))
print("total", sum(len(v) for v in by.values()))
sys.exit(1 if bad else 0)
