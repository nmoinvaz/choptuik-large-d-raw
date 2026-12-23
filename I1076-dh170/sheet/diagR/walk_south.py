import sys, json, math
sys.path.insert(0, "/home/nathan/Source/choptuik-1076s/solver/inner_stokes")
import sheetcount as S
def main():
    A = 3.7873456
    a, b = (A, 0.21904321), (A, 0.20654321)
    anc = {a: complex(0.01764198215619376, -0.5430625303359211)}
    cache = "/home/nathan/Source/out-1076s/diagR/points_M3_r0.249_walkS.jsonl"
    F = S.SheetMultiplier(3, cache, 2, r1=S.R1, ymax=1e2, m3fix=True, bounds=S.BOUNDS, anchors=anc)
    reached, why, pts = S.walk(F, a, b, h0=0.003125, hmax=0.003125, hmin=1e-5, dF3=0.01)
    print("reached", reached, "cause", why, flush=True)
    for p in [a] + list(pts) + [b]:
        g = F.f3(p)
        print(f"wf {p[1]:.8f} F3 {g}", flush=True)


if __name__ == "__main__":
    main()
