"""#1230 step 1 control: D 1000's start made here (make_starts.sh, the ladder state D1000.npz joined to x_J = sqrt(1/2))
against #1129's own planted start start/D1000_zJ0.5.npz, which join_start.py made from the same state.

  python3 control_d1000.py V_D1000.json MINE.npz PLANTED.npz [--tol=1e-60] [--mutate=shift]

Two machines' worth of the same code path, so this checks the wiring (the path, the layout, the coordinates), not the
physics: V^T z and z agree to tol, or the run stops. Output: max |z - z'| relative to max |z|, max |c - c'| and the
coordinates' own size. --mutate=shift moves c_0 of the first start by 1e-55 before the comparison: it must FAIL at tol 1e-60.
"""
import json
import sys

import mpmath as mp

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import coords as cd  # noqa: E402

mp.mp.dps = 150


def main():
    pos = [a for a in sys.argv[1:] if not a.startswith("--")]
    tol = mp.mpf(cd.arg("tol", "1e-60"))
    mut = cd.arg("mutate", "")
    if mut not in ("", "shift"):
        raise SystemExit("--mutate takes shift")
    V = [[mp.mpf(s) for s in row] for row in json.load(open(pos[0]))["V"]]
    za, ma = cd.read_state(pos[1])
    zb, mb = cd.read_state(pos[2])
    assert len(za) == len(zb) == 289, (len(za), len(zb))
    for k in ("D_str", "M", "nodes", "kfreeze"):
        assert ma[k] == mb[k], (k, ma[k], mb[k])
    ca, cb = cd.coords(V, za), cd.coords(V, zb)
    if mut == "shift":
        ca[0] += mp.mpf("1e-55")
        za[0] += mp.mpf("1e-55")
    dz = max(abs(x - y) for x, y in zip(za, zb)) / max(abs(x) for x in zb)
    dc = max(abs(x - y) for x, y in zip(ca, cb))
    size = max(abs(x) for x in cb)
    ok = dz <= tol and dc <= tol * size
    print(f"D {ma['D_str']} M {ma['M']} nodes {ma['nodes']}: max|z-z'|/max|z| {mp.nstr(dz, 3)}, max|c-c'| {mp.nstr(dc, 3)} "
          f"(coordinates up to {mp.nstr(size, 3)}); tol {mp.nstr(tol, 2)}, mutate '{mut or '-'}': {'PASS' if ok else 'FAIL'}")
    print("c[22], c[23] mine   :", mp.nstr(ca[22], 25), mp.nstr(ca[23], 25))
    print("c[22], c[23] planted:", mp.nstr(cb[22], 25), mp.nstr(cb[23], 25))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
