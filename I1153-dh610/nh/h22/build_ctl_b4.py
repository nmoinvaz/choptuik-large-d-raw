#!/usr/bin/env python3
"""#1153 h22: the two control builds of t5's hc 15 Dec 2026, and where state 0's residual sits.

    python3 build_ctl_b3.py --ctl cubic|copy|copy:DELTA|secant march_rn.py's --build arguments (OUT Z1 Z2 Z3 D --tag T ...)
    python3 build_ctl_b3.py --selftest [--mutate shift]

march_rn.py --build with the start state replaced: copy keeps Z1's unknowns, Delta included, at the new D; secant is the
line through Z1 and Z2 (pilot.extrapolate); cubic leaves the start as the build makes it (the table only); copy:DELTA is copy with Delta replaced by the decimal DELTA; Z3 (and --z4) is read and not used. Everything after the start is the build's own
(the series control, hold, the chart designed on the predicted state's march, B1, B2). Chart.F is wrapped to keep the
residual vector and to return the stored value when called again on the same unknowns, which the build does twice on the
new chart (the plan check, then the kernel line): the same number, one residual evaluation instead of two.
After the build, the table of the residual by block, matched with the plans' step counts: block 0 is the condition at the
first node, block s + 1 the end of segment s (s = 0..20), block 22 the horizon, as hp/i1153/fblocks.py reads block_norms.
The selftest plants a spike in block 7 (the valley segment's end) and checks the table names it; --mutate shift reads the
blocks one off and must exit 1.
"""
import os
import sys

HP = os.path.expanduser("~/Source/choptuik-1153-nh/hp")
sys.path.insert(0, HP)
sys.path.insert(0, os.path.join(HP, "i1153"))
import numpy as np  # noqa: E402

FIELDS = ("f0", "f1", "f2", "f3")


def report(F, M, nodes, segs_z1, segs_new, valley_b, shift=0):
    """lines of the table of F by block, and the (block, field, row, value) of the largest entry"""
    n = 4 * M
    nb = (len(F) - 1) // n
    out = []
    big = (-1, 0, 0, 0.0)
    body = np.roll(F[:-1], -shift * n)  # shift: the control, every block read one off
    out.append("| block | what | max abs F | field | row | steps Z1 | steps new | differs |")
    out.append("|---|---|---|---|---|---|---|---|")
    for b in range(nb):
        blk = body[b * n:(b + 1) * n].reshape(4, M)
        a = np.abs(blk)
        f = int(a.max(axis=1).argmax())
        j = int(a[f].argmax())
        v = float(a[f, j])
        if v > big[3]:
            big = (b, f, j, v)
        if b == 0:
            what, z1, nw = f"node 0 (x {nodes[0]:.4g})", "", ""
        elif b <= len(segs_new):
            s = b - 1
            z1, nw = len(segs_z1[s]) - 1, len(segs_new[s]) - 1
            what = f"end of segment {s} (x {nodes[s]:.4g} to {nodes[s + 1]:.4g})" + (" valley" if s == valley_b else "")
        else:
            what, z1, nw = f"horizon (after x {nodes[-1]:.4g})", "", ""
        out.append(f"| {b} | {what} | {v:.3e} | {FIELDS[f]} | {j} | {z1} | {nw} | "
                   f"{'yes' if z1 != '' and z1 != nw else ''} |")
    out.append(f"\nphase row {abs(float(F[-1])):.3e}; largest entry: block {big[0]}, {FIELDS[big[1]]}, row {big[2]}, {big[3]:.3e}")
    return out, big


def selftest(mutate):
    M, K = 4, 22
    F = np.zeros(4 * M * (K + 1) + 1)
    F[7 * 4 * M + 2 * M + 1] = 1e-3
    nodes = [0.001 * (i + 1) for i in range(K)]
    segs = [list(range(5)) for _ in range(K - 1)]
    segs[6] = list(range(30))
    _, big = report(F, M, nodes, segs, segs, 6, shift=1 if mutate == "shift" else 0)
    ok = big[:3] == (7, 2, 1) and abs(big[3] - 1e-3) < 1e-15
    print(f"{'ok' if ok else 'WRONG'}: planted block 7, field f2, row 1: read {big}")
    return 0 if ok else 1


def main():
    argv = sys.argv[1:]
    if "--selftest" in argv:
        return selftest(argv[argv.index("--mutate") + 1] if "--mutate" in argv else "")
    i = argv.index("--ctl")
    ctl = argv[i + 1]
    if ctl.split(":")[0] not in ("cubic", "copy", "secant"):
        raise SystemExit("--ctl is cubic, copy, copy:DELTA or secant")
    del argv[i:i + 2]
    j = argv.index("--build")
    out, z1_path = os.path.abspath(argv[j + 1]), os.path.abspath(argv[j + 2])
    tag = argv[argv.index("--tag") + 1] if "--tag" in argv else "mq"
    import march_rn
    from hpkernel.driver import load
    pilot = march_rn.pilot
    orig_start = pilot.start_state

    def start_state(zh, zl, meta, D=None, Delta0=None, prev=None, prev2=None, prev3=None):
        if ctl == "cubic":
            return orig_start(zh, zl, meta, D, Delta0, prev, prev2, prev3)
        if ctl.startswith("copy"):
            r = orig_start(zh, zl, meta, D, ctl.split(":", 1)[1] if ":" in ctl else Delta0)
            r[2]["quad"] = dict(ctl=ctl)
        else:
            r = orig_start(zh, zl, meta, D, Delta0, prev)
            r[2]["quad"] = dict(ctl="secant", **r[2]["secant"])
        return r

    charts = []

    def F_keep(self, zh, zl):
        last = getattr(self, "_stored", None)
        if last is not None and np.array_equal(last[0], zh) and np.array_equal(last[1], zl):
            return last[2]
        fh, fl = self.s.residual(zh, zl)
        vec = np.asarray(fh) + np.asarray(fl)
        v = float(np.abs(vec).max())
        v = v if np.isfinite(v) else float("inf")
        self._stored = (np.array(zh), np.array(zl), v, vec)
        if self not in charts:
            charts.append(self)
        return v

    pilot.start_state = start_state
    pilot.Chart.F = F_keep
    sys.argv = ["march_rn.py"] + argv
    rc = march_rn.main()
    if not charts or len(charts[-1]._stored) < 4:
        print("no residual kept: no table")
        return rc
    ch = charts[-1]
    vec = ch._stored[3]
    nodes = list(ch.nodes)
    z1m = load(z1_path)[2]
    valley_b = ch.b
    lines, big = report(vec, ch.M, nodes, z1m["segs"], ch.segs, valley_b)
    head = (f"# {os.path.basename(out)}: residual by block of the --ctl {ctl} build at D {ch.D}\n\n"
            f"state 0 max|F| {ch._stored[2]:.4e}, D {ch.D}, valley segment {valley_b}, plan steps of the valley: Z1 "
            f"{len(z1m['segs'][valley_b]) - 1}, new {len(ch.segs[valley_b]) - 1}\n\n")
    text = head + "\n".join(lines) + "\n"
    open(os.path.join(out, f"{tag}_blocks.md"), "w").write(text)
    print(text)
    return rc


if __name__ == "__main__":
    sys.exit(main())
