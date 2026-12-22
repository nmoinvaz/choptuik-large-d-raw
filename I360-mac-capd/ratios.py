import sys, os
O = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.expanduser("~/Source/choptuik-sa-i360/solver/proof/capd_flow"))
import flow_io as F, box_test as T
S = F.S
def ref(d, row, tag):
    nc = F.ncomp(d["M"])
    if tag.startswith("ray"):
        return [(S.arb_str(a), S.arb_str(b)) for a, b in d["starts"][tag[3:]][:nc + 1]]
    dk = row["discs"][int(tag.split("_")[1])]
    return [(S.manexp(a), S.manexp(b)) for a, b in dk["Y0"]] + [(S.manexp(dk["w"][0]), None)]
for ray, rows, log in (("raw_in/ray.json", "raw_in/row_21_inputs.json", "m7/row21_mp_k.log"), ("raw_in/ray.json", "raw_in/row_21_inputs.json", "m7/row21_mp.log"),
                       ("raw_in/ray.json", "raw_in/row_00_inputs.json", "m7/row00_head_mp.log"), ("raw_in/ray.json", None, "m7/ray1_mp.log"),
                       ("raw_in/ray.json", "raw_in/row_21_inputs.json", "m7/row21_double_kv0.125_kc128.log")):
    d = F.load(f"{O}/{ray}"); row = F.load(f"{O}/{rows}") if rows else None; M = d["M"]; nc = F.ncomp(M)
    print("==", log)
    for tag, b in F.read_log(f"{O}/{log}")[0].items():
        if tag == "start" or len(b) < 2 * nc + 1: continue
        r = ref(d, row, tag); q = []
        for k in range(nc):
            for p in (0, 1):
                a = F.scale(r[k][p], F.unit(M, k)); x = b[2 * k + p]
                size = max(abs(a[0]), abs(a[1]))
                q.append((float(S.rad(x) / S.rad(a)) if S.rad(a) else float("inf"), T.comp_name(M, 2 * k + p), float(S.rad(a)), float(S.rad(x)), float(S.mid(a)),
                          float(abs(S.mid(x) - S.mid(a)) / (S.rad(x) + S.rad(a)))))
        q.sort(reverse=True)
        med = q[len(q) // 2][0]
        rm = max(v[3] for v in q) / max(v[2] for v in q)
        print(tag, "largest radii ratio %.2f median %.2f" % (rm, med), "| worst:", " ".join("%s %.1f (stored %.0e, mid %.0e)" % (n, v, s, m) for v, n, s, x, m, e in q[:3]), "sep %.1e" % max(v[5] for v in q))
