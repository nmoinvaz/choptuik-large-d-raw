# gap 2's next list, at xi1 0.15. usage: gap2_more.py front|refine|low
#  low: the midpoints the count asks for at A <= 6.05 that no record has yet
#  front: every base point without a value, and the half-step points between it and its valued base neighbors
#  refine: the midpoints `gap_count.py cells --need` asks for that no record has yet
# both leave out A >= 6.4 with w >= 1.775, where the path to xi1 = 0.15 runs into a singularity and a tune does not end
import json, sys
sys.path.insert(0, "D:/choptuik-gapcount/solver/inner_stokes")
import gap_count as G

D = "D:/choptuik-gapcount-out/gap2"
key, val, why = G.read(D + "/g_grid.jsonl")


def singular(k):
    return k[0] >= 6.4 - 1e-9 and k[1] >= 1.775 - 1e-9


if sys.argv[1] == "front":
    base = G.base_points(G.GAPS["2"])
    miss = [k for k in base if k not in val and not singular(k)]
    want = set()
    for a, w in miss:
        for da, dw in ((0.1, 0), (-0.1, 0), (0, 0.05), (0, -0.05)):
            if (G.r9(a + da), G.r9(w + dw)) in val:
                h = (G.r9(a + da / 2), G.r9(w + dw / 2))
                if h not in val and not singular(h):
                    want.add(h)
        want.add((a, w))
    print(f"front: {len(miss)} base points without a value outside the corner, {len(want)} to tune")
elif sys.argv[1] == "low":
    _, need, _ = G.count(val, G.GAPS["2"], why)
    want = {k for k in need if k not in key and k[0] <= 6.05 + 1e-9}
    print(f"low: {len(want)} midpoints at A <= 6.05 with no record")
else:
    need = [tuple(G.r9(float(x)) for x in line.split(",")) for line in open(D + "/need2.txt")]
    want = {k for k in need if k not in key and not singular(k)}
    print(f"refine: {len(need)} midpoints asked, {len(want)} new and outside the corner")
with open(D + "/list.txt", "w") as fh:
    fh.writelines(f"{a},{w}\n" for a, w in sorted(want))
