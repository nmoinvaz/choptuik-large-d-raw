# m457: reads the check logs of the perturbed copies, applies the pre-registered control rule and bands; no solver run
# usage: verdict.py <dir>      verdict.py --selftest
import re, sys, os

TOP, BOT, CTRL, NOISE = 1e-3, 1e-20, 100.0, 100.0


def band(s):
    return "high (>= 1e-3)" if s >= TOP else ("low (< 1e-20)" if s < BOT else "middle")


def edge(s):
    return [e for e in (TOP, BOT) if e / 4 <= s <= 4 * e]


def read_F(path):
    for line in open(path):
        m = re.search(r"\|F\| ([0-9.]+e[-+]?\d+)", line)
        if m: return float(m.group(1))
    return None


def read_norms(path):
    out = {}
    for line in open(path):
        m = re.match(r"\s+(\S+): applied perturbation max (\S+), 2-norm (\S+)", line)
        if m: out[m.group(1)] = (float(m.group(2)), float(m.group(3)))
    return out


def judge(F, N, base_F=2.745e-28):
    """F, N: dicts name -> |F|, name -> (max, 2-norm). Returns lines and the control state."""
    lines, ok = [], True
    c = F["z_wlate_x1000"] / F["z_wlate"]
    lines.append(f"control: |F(z+1000w)| / |F(z+w)| = {c:.3g} (rule: above {CTRL:g})")
    if not c > CTRL:
        lines.append("CONTROL FAILED: the measurement says nothing; stop and report")
        ok = False
    for n in F:
        if n in ("z_base", "z_wlate_x1000") or n not in N: continue
        mx, l2 = N[n]
        s_max, s_2 = F[n] / mx, F[n] / l2
        tag = "" if F[n] > NOISE * base_F else "  [|F| within 100x of the base's: upper bound only]"
        e = edge(s_max)
        lines.append(f"{n:16s} |F| {F[n]:.3e}  |w|max {mx:.3e}  |w|2 {l2:.3e}  sigma_eff(max) {s_max:.3e}  (2-norm) {s_2:.3e}  band {band(s_max)}"
                     + (f"  [within 4x of the {e} edge]" if e else "") + tag)
    return lines, ok


def selftest():
    N = {"z_wlate": (1.5e-2, 5e-2), "z_wlate_x1000": (15.0, 50.0), "z_wearly": (3.8e-3, 1.5e-2)}
    cases = {
        "high": ({"z_wlate": 1e-3, "z_wlate_x1000": 1.0, "z_wearly": 2.5e-4}, True, "high"),
        "middle": ({"z_wlate": 1e-12, "z_wlate_x1000": 1e-8, "z_wearly": 2.5e-13}, True, "middle"),
        "low": ({"z_wlate": 1e-23, "z_wlate_x1000": 1e-19, "z_wearly": 2e-24}, True, "low"),
        "control broken": ({"z_wlate": 1e-3, "z_wlate_x1000": 5e-2, "z_wearly": 2.5e-4}, False, "high"),
    }
    bad = 0
    for k, (F, ok_exp, band_exp) in cases.items():
        lines, ok = judge(F, N)
        got = [l for l in lines if l.startswith("z_wlate ")][0]
        hit = ok == ok_exp and f"band {band_exp}" in got
        print(("pass" if hit else "FAIL"), k, "|", got[-60:])
        bad += not hit
    return bad


if __name__ == "__main__":
    if sys.argv[1] == "--selftest": sys.exit(selftest())
    d = sys.argv[1]
    N = read_norms(f"{d}/build_w.out")
    F = {}
    for n in sorted(N):
        p = f"{d}/chk_{n}.log"
        if os.path.exists(p) and read_F(p) is not None: F[n] = read_F(p)
    for n in ("z_base", "z63_base", "z55_base"):
        p = f"{d}/chk_{n}.log"
        if os.path.exists(p) and read_F(p) is not None: F[n] = read_F(p)
    print({k: f"{v:.3e}" for k, v in F.items()})
    if "z_wlate" in F and "z_wlate_x1000" in F:
        lines, ok = judge(F, N, F.get("z_base", 2.745e-28))
        print("\n".join(lines))
        sys.exit(0 if ok else 3)
    print("evaluations 1 and 2 are not both done")
