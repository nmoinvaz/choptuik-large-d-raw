"""Content of a state's residual blocks (t5, 2026-12-10 14:58 UTC): per block, its x range, the max |F| of each field
(p, m, a, c), the harmonic holding the field's max amplitude, and its share of the squared harmonic amplitudes above k = M/4;
for the largest block, the last block and the centre block. Rows are physical values on the half grid (hp/src/model.rs); the
fields are p, m odd (antiperiodic on the half grid: odd harmonics) and a, c even (periodic: even harmonics), as lowD_dd.fill_tail.

    python -I block_content.py STATE.npz [--threads=8] [--out=F.jsonl] [--selftest]
  needs hp on sys.path: run with PYTHONPATH not set but cwd hp/ is not used by -I, so give HP: --hp=<hp dir>

--selftest [--mutate=1 for the failing control]: (1) planted layout: the state's node-4 field j is changed by 1e-6 and block 4's rows of that field must carry
the change (j = 0..3); (2) planted harmonic: a synthetic odd field of one harmonic k must read k with share 1 when k > M/4
and 0 when k < M/4 (and the even case)."""
import json
import os
import sys

import numpy as np

opt = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
sys.path.insert(0, os.path.abspath(opt["hp"]))
from hpkernel import driver as drv  # noqa: E402
import lowD_dd  # noqa: E402

FIELDS = ("p", "m", "a", "c")
PAR = ("odd", "odd", "even", "even")


def spectrum(row, parity):
    """amplitudes by harmonic number k of a row on the half grid (M points): odd k for an antiperiodic field, even k else"""
    M = len(row)
    if parity == "odd":
        c = np.abs(np.fft.rfft(np.r_[row, -row]) / M)
        return np.arange(1, len(c), 2), c[1::2]
    c = np.abs(np.fft.rfft(np.r_[row, row]) / M)
    return np.arange(0, len(c), 2), c[0::2]


def field_report(row, parity, M):
    k, a = spectrum(row, parity)
    tot = float((a ** 2).sum())
    hi = float((a[k > M // 4] ** 2).sum())
    return dict(max=float(np.abs(row).max()), k_peak=int(k[int(np.argmax(a))]), share_above_M4=(hi / tot if tot > 0 else None))


def block_report(F, b, M, nodes, nb):
    rows = F[b * 4 * M:(b + 1) * 4 * M].reshape(4, M)
    if b == 0:
        xr = f"centre series -> node 0 (x 0 .. {nodes[0]:g})"
    elif b == nb - 1:
        xr = f"node {b - 1} (x {nodes[b - 1]:g}) -> horizon series (x {nodes[b - 1]:g} .. 1)"
    else:
        xr = f"node {b - 1} -> node {b} (x {nodes[b - 1]:g} .. {nodes[b]:g})"
    return dict(block=b, x_range=xr, fields={FIELDS[j]: field_report(rows[j], PAR[j], M) for j in range(4)})


def read(path, threads):
    zh, zl, m = drv.load(path)
    M, nodes = int(m["M"]), list(m["nodes"])
    s = drv.make_solver(m["D"], M, nodes=nodes, kt=m["kt"], kc=int(m["kc"]), ks=int(m["ks"]), segs=m["segs"], threads=threads)
    Fh, Fl = s.residual(zh, zl)
    F = np.asarray(Fh) + np.asarray(Fl)
    nb = (len(F) - 1) // (4 * M)
    blocks = [float(np.abs(F[b * 4 * M:(b + 1) * 4 * M]).max()) for b in range(nb)]
    top = int(np.argmax(blocks))
    tc, th = lowD_dd.tails(s, zh, zl, nodes, M)
    return dict(state=path, D=float(m["D"]), M=M, kc=int(m["kc"]), ks=int(m["ks"]), F=float(np.abs(F).max()), nb=nb, top=top,
                tail_c=tc, tail_h=th, blocks=[block_report(F, b, M, nodes, nb) for b in sorted({top, nb - 1, 0})],
                block_max=[f"{v:.1e}" for v in blocks]), (s, zh, zl, m, F)


def selftest(path, threads):
    r, (s, zh, zl, m, F0) = read(path, threads)
    M = int(m["M"])
    ok = True
    for j in range(4):
        zp = np.array(zh, float)
        zp[2 * M + 4 * M * 4 + j * M + 3] += 1e-6          # node 4, field j, grid point 3
        Fh, Fl = s.residual(zp, zl)
        d = (np.asarray(Fh) + np.asarray(Fl) - F0)[4 * 4 * M:5 * 4 * M].reshape(4, M)
        got = int(np.argmax(np.abs(d).max(axis=1)))
        want = (j + int(opt.get("mutate", 0))) % 4         # --mutate=1: the control, a wrong expected field must FAIL
        hit = abs(d[want, 3]) > 0.5e-6 and got == want
        print(f"layout: node-4 field {FIELDS[j]} +1e-6 at point 3 -> block 4 field {FIELDS[got]} point {int(np.argmax(np.abs(d[got])))} change {np.abs(d[got]).max():.2e}: {'ok' if hit else 'FAIL'}")
        ok &= hit
    th = (np.arange(M) + 0.5) * np.pi / M
    for par, ks in (("odd", (3, M // 4 + 5)), ("even", (4, M // 4 + 6))):
        for k in ks:
            rep = field_report(np.cos(k * th), par, M)
            want = 1.0 if k > M // 4 else 0.0
            hit = rep["k_peak"] == k and abs(rep["share_above_M4"] - want) < 1e-9
            print(f"harmonic: {par} k {k}: peak {rep['k_peak']}, share above M/4 {rep['share_above_M4']:.3f} (want {want:g}): {'ok' if hit else 'FAIL'}")
            ok &= hit
    return 0 if ok else 1


if __name__ == "__main__":
    paths = [a for a in sys.argv[1:] if not a.startswith("--")]
    th = int(opt.get("threads", 8))
    if "--selftest" in sys.argv:
        sys.exit(selftest(paths[0], th))
    for p in paths:
        r, _ = read(p, th)
        if opt.get("out"):
            open(opt["out"], "a").write(json.dumps(r) + "\n")
        print(f"D {r['D']:g} M {r['M']} ks {r['ks']} |F| {r['F']:.2e} largest block {r['top']} of 0..{r['nb'] - 1}; tail_c {r['tail_c']:.1e} tail_h {r['tail_h']:.1e}")
        print("  per block max |F|: " + " ".join(r["block_max"]))
        for b in r["blocks"]:
            print(f"  block {b['block']}: {b['x_range']}")
            for f, v in b["fields"].items():
                sh = v["share_above_M4"]
                print(f"    {f}: max {v['max']:.2e}  peak harmonic {v['k_peak']}  share of squared amplitudes above k = M/4 {sh:.3f}")
