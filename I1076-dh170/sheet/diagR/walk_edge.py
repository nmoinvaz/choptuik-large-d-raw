import sys, json, math
sys.path.insert(0, "/home/nathan/Source/choptuik-1076s/solver/inner_stokes")
import sheetcount as S
RAW = "/home/nathan/Source/out-1076s/rawin/I1021-dh610"
O = "/home/nathan/Source/out-1076s/diagR"


def main():
    name, a_from, a_to, procs = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    wf = 0.20654321
    anc = S.anchor_sources(RAW, "R", O + "/anchors_R.json")
    a, b = (a_from, wf), (a_to, wf)
    F = S.SheetMultiplier(3, f"{O}/points_M3_r0.249_{name}.jsonl", procs, r1=S.R1, ymax=1e2, m3fix=True,
                          bounds=S.BOUNDS, anchors={S.AC.Multiplier.key(a): anc[S.AC.Multiplier.key(a)]})
    reached, why, pts = S.walk(F, a, b, h0=0.0125, hmax=0.0125, hmin=1e-4, dF3=0.01)
    print("reached", reached, "cause", why, flush=True)
    for p in [a] + list(pts) + [b]:
        print(f"A {p[0]:.9f} F3 {F.f3(p)}", flush=True)


if __name__ == "__main__":
    main()
