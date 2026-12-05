#!/usr/bin/env python3
"""#1206 Amendment 6: the rule's outcome per n_s and variant, exact D (../exactD/real) against the first run (../real), from the scan JSONs.
    python3 table_exactD.py > ../exactD/table_exactD.out
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..")
TAGS = ["primary", "tscale_third", "tscale_x3", "floor1e-23", "floor1e-21", "incl_excluded"]


def load(d, tag):
    return json.load(open(os.path.join(RAW, d, f"scan_{tag}.json")))


def main():
    new, old = {t: load(os.path.join("exactD", "real"), t) for t in TAGS}, {t: load("real", t) for t in TAGS}
    print("selected K by variant and n_s (None: no K passes at K and at the next scan K); first run -> exact D")
    nss = list(new["primary"]["scans"])
    print(f"{'variant':15s}" + "".join(f"{ns:>16s}" for ns in nss))
    for t in TAGS:
        print(f"{t:15s}" + "".join(f"{str(old[t]['scans'][ns]['Ksel']) + ' -> ' + str(new[t]['scans'][ns]['Ksel']):>16s}" for ns in nss))
    print("\nprimary scan, exact D: held-out z (H_t, H_d), Delta_inf - ladder in E, W, rules a-d, at K 36, 40, 48")
    print(f"{'n_s':>6s} {'K':>3s} {'max z Ht':>9s} {'at D':>7s} {'max z Hd':>9s} {'at D':>6s} {'dDinf/E':>8s} {'W':>7s}  a b c d")
    for ns in nss:
        for K in ("36", "40", "48"):
            e = new["primary"]["scans"][ns]["entries"][K]
            p = e["passes"]
            print(f"{ns:>6s} {K:>3s} {e['max_zHt']:9.3g} {e['D_zHt']:7.4g} {e['max_zHd']:9.3g} {e['D_zHd']:6g} {e['dinf_over_E']:8.3g} {p['W']:7.3g}  "
                  + " ".join("1" if p[k] else "0" for k in "abcd"))
    print("\nfirst run (float D), n_s -18.2, the smallest-W K: " + ", ".join(
        f"K {K}: W {old['primary']['scans']['-18.2']['entries'][K]['passes']['W']:.3g}" for K in ("32", "36", "40", "48")))


if __name__ == "__main__":
    main()
