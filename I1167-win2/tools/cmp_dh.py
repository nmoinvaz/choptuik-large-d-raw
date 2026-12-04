import sys, os
sys.path.insert(0, "D:/choptuik-i1167/solver/proof")
import step5_compare as C
D, M = sys.argv[1], sys.argv[2]
pairs = [("data/A_M_point_M1.json", "data/A_M_point_M1.json"), ("data/A_M_box_M1_1e-9.json", "data/A_M_box_M1_1e-9.json"),
         ("lemma6b1_runs/ray.json", "lemma6b1_runs_ci/ray.json"), ("lemma6b1_runs/row_11.json", "lemma6b1_runs_ci/row_11.json")]
for dh, mine in pairs:
    a, b = C.load_leaves(os.path.join(D, dh)), C.load_leaves(os.path.join(M, mine))
    d = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
    print(f"{mine}: {len(a)} leaves, {len(d)} differ", d[:3], "| digests", C.digest(os.path.join(D, dh))[:16], C.digest(os.path.join(M, mine))[:16])
for sid, mid in (("m1_c1", "m1_c1"), ("cover_M1_ray", "ci_cover_ray")):
    ta = C.norm_text(os.path.join(D, "step_logs", sid + ".log"), skip_first=True)
    tb = C.norm_text(os.path.join(M, "step_logs", mid + ".log"), skip_first=True)
    print(sid, "log lines", len(ta), len(tb), "differ:", sum(1 for x, y in zip(ta, tb) if x != y) + abs(len(ta) - len(tb)))
