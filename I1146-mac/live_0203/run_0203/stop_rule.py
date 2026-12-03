"""Stop rule for a far point's M 48 harmonic releases (#1146): prints `continue` or `stop after hN` with its numbers.

Shifts s_n are each stage's own first-order Delta shift (taken + pending - carried; release_shifts.py). The h13 stage at
M 48 corrects the resample and patch (its shift, about -1.2e-17, is the same at every far point) and is not part of the
decay, so the fits use n >= 15. A fitted ratio rho is the fall of |s_n| per two harmonics:
  own   : least squares of log10|s_n| on n over 15..N at this far point (needs two stages);
  ref D : the same fit over 15..min(N, last) at another far point. The patch-error model s_n(D) = A_n w(D) makes the
          ratio the same at every D, so each reference is a fit against D at fixed n.
rho_hi and rho_lo are the max and min over the choices (a spread over fit choices, not a bound). After completed stage N:
  tail T = |s_N| rho / (1 - rho), infinite for rho >= 1;
  (a) T(rho_hi) < bar/10;
  (b) |s_N / s_{N-2}| <= rho_pre, the largest ratio fitted without s_N (own over 15..N-2, and the references), so the last
      measured fall confirms a fit made before it;
  (c) |pending_N| + T(rho_hi) < ddelta: otherwise a later stage would take a step (release_ls takes any pending step
      above --ddelta), so stopping would change Delta. This condition is added to the issue's (a) and (b).
The verdict is `stop after hN` for the first completed N that passes (a), (b) and (c), else `continue`.
Usage:
  python3 stop_rule.py ROOT TARGET REF [REF ...] [--bar 2.1e-25] [--ddelta 1e-25] [--mutate=slow|planted|drop_last]
  TARGET, REF = D:M:folder1+folder2 (M 48 tail chains, as in release_shifts.py); ROOT holds the folders.
Controls (#1146 step 5); each exits 1 when it does not fire as stated:
  --mutate=slow      : the target's shifts replaced by s_n = s_13 10^-((n-13)/2) through h23; must print continue.
  --mutate=planted   : target and references replaced by s_n = 1e-21 rho0^((n-15)/2), n = 15..23, rho0 the geometric
                       mean of the measured h15 -> h17 ratios; must stop at the N computed in closed form.
  --mutate=drop_last : the stage that decided the verdict (or the last completed one) and all after it are dropped;
                       the verdict must change or the tail's spread must widen.
"""
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from release_shifts import read_chain  # noqa: E402

N0 = 15
NMAX = 23


def completed(rows):
    return {r["harm"]: dict(s=float(r["shift"]), p=float(r["pending"]), outcome=r["outcome"])
            for r in rows if r["outcome"] in ("released", "floor")}


def lsq_ratio(st, lo, hi):
    ns = [n for n in sorted(st) if lo <= n <= hi and st[n]["s"] != 0.0]
    if len(ns) < 2:
        return None
    ys = [math.log10(abs(st[n]["s"])) for n in ns]
    mn = sum(ns) / len(ns)
    my = sum(ys) / len(ys)
    b = sum((n - mn) * (y - my) for n, y in zip(ns, ys)) / sum((n - mn) ** 2 for n in ns)
    return 10.0 ** (2.0 * b)


def tail(s, rho):
    return math.inf if rho is None or rho >= 1.0 else abs(s) * rho / (1.0 - rho)


def evaluate(st, refs, bar, ddelta):
    """One line per completed N >= 17; returns (verdict N or None, lines, numbers at the decisive N)."""
    lines = []
    last = None
    for N in sorted(n for n in st if n >= N0 + 2):
        if N - 2 not in st:
            continue
        ch = {"own": lsq_ratio(st, N0, N)}
        pre = {"own": lsq_ratio(st, N0, N - 2)}
        for D, rs in refs.items():
            ch[f"D{D}"] = lsq_ratio(rs, N0, N)
            pre[f"D{D}"] = lsq_ratio(rs, N0, N)
        vals = [v for v in ch.values() if v is not None]
        pvals = [v for v in pre.values() if v is not None]
        rho_hi, rho_lo = (max(vals), min(vals)) if vals else (None, None)
        rho_pre = max(pvals) if pvals else None
        sN, sP, pN = st[N]["s"], st[N - 2]["s"], st[N]["p"]
        fall = abs(sN / sP) if sP else math.inf
        T_hi, T_lo = tail(sN, rho_hi), tail(sN, rho_lo)
        a = T_hi < bar / 10
        b = rho_pre is not None and fall <= rho_pre * (1 + 1e-9)  # 1e-9: rounding of the log fit
        c = abs(pN) + T_hi < ddelta
        last = dict(N=N, sN=sN, sP=sP, pN=pN, fall=fall, rho_hi=rho_hi, rho_lo=rho_lo, rho_pre=rho_pre, T_hi=T_hi,
                    T_lo=T_lo, a=a, b=b, c=c, choices=ch)
        f = lambda v: "none" if v is None else f"{v:.3e}"  # noqa: E731
        lines.append(f"  h{N}: s_N {sN:+.3e}, s_N-2 {sP:+.3e}, fall {fall:.3e}; rho choices "
                     + ", ".join(f"{k} {f(v)}" for k, v in ch.items())
                     + f"; rho_pre {f(rho_pre)}; tail {T_lo:.2e} to {T_hi:.2e}; pending {pN:+.2e}; "
                     + f"(a) {'pass' if a else 'FAIL'} (bar/10 {bar / 10:.1e}), (b) {'pass' if b else 'FAIL'}, "
                     + f"(c) {'pass' if c else 'FAIL'} (ddelta {ddelta:.0e})")
        if a and b and c:
            return N, lines, last
    return None, lines, last


STARTS = re.compile(r"^\s+h(\d+) outer (\d+) \(.*\) starts (\d\d):(\d\d):(\d\d) UTC")
TARGET = re.compile(r"^    h(\d+) outer (\d+): target \|F\| \S+, harmonic-\d+ step \S+ \((\d+) s\)")


def stage_times(root, folders):
    """Wall seconds per stage from the outer-0 start lines (wrap-aware), the last stage from its target lines."""
    starts, targets = [], {}
    for f in folders:
        t0 = None
        with open(os.path.join(root, f, "rls.log")) as fh:
            for line in fh:
                m = STARTS.match(line)
                if m and m.group(2) == "0":
                    t = int(m.group(3)) * 3600 + int(m.group(4)) * 60 + int(m.group(5))
                    if t0 is not None and t < t0 % 86400:
                        t += 86400 * (t0 // 86400 + 1)
                    elif t0 is not None:
                        t += 86400 * (t0 // 86400)
                    t0 = t
                    starts.append((int(m.group(1)), t, f))
                m = TARGET.match(line)
                if m:
                    targets[int(m.group(1))] = int(m.group(3))
    dur = {}
    for (n, t, f), (n2, t2, f2) in zip(starts, starts[1:]):
        if f == f2:
            dur[n] = t2 - t
    return dur, targets


def plant_slow(st):
    s13 = st[13]["s"]
    return {n: dict(s=s13 * 10.0 ** (-(n - 13) / 2), p=0.0, outcome="released") for n in range(13, NMAX + 1, 2)}


def plant_geo(rho0, amp=1e-21):
    return {n: dict(s=-amp * rho0 ** ((n - N0) / 2), p=0.0, outcome="released") for n in range(N0, NMAX + 1, 2)}


def closed_form_stop(rho0, bar, ddelta, amp=1e-21):
    for N in range(N0 + 2, NMAX + 1, 2):
        T = amp * rho0 ** ((N - N0) / 2) * rho0 / (1 - rho0)
        if T < bar / 10 and T < ddelta:
            return N
    return None


def main(argv):
    opts = {"--bar": 2.1e-25, "--ddelta": 1e-25}
    mutate, args, i = "", [], 0
    while i < len(argv):
        a = argv[i]
        if a.startswith("--mutate="):
            mutate = a.split("=", 1)[1]
        elif a in opts:
            opts[a] = float(argv[i + 1])
            i += 1
        else:
            args.append(a)
        i += 1
    bar, ddelta = opts["--bar"], opts["--ddelta"]
    root = args[0]
    specs = [s.split(":", 2) for s in args[1:]]
    chains = [(D, int(M), fs.split("+")) for D, M, fs in specs]
    D, M, folders = chains[0]
    st = completed(read_chain(root, D, M, folders))
    refs = {Dr: completed(read_chain(root, Dr, Mr, fr)) for Dr, Mr, fr in chains[1:]}
    print(f"far point D {D}, M {M}: completed stages "
          + ", ".join(f"h{n} {v['s']:+.3e} ({v['outcome']}, pending {v['p']:+.2e})" for n, v in sorted(st.items())))
    print(f"references: " + "; ".join(f"D {Dr} h{min(rs)}-h{max(rs)}" for Dr, rs in refs.items() if rs))
    print(f"bar {bar:.2e} (bar/10 {bar / 10:.2e}), ddelta {ddelta:.0e}" + (f", mutate={mutate}" if mutate else ""))
    expect = None
    if mutate == "slow":
        st = plant_slow(st)
        expect = "continue"
    elif mutate == "planted":
        r = [abs(rs[17]["s"] / rs[15]["s"]) for rs in [st] + list(refs.values()) if 15 in rs and 17 in rs]
        rho0 = math.exp(sum(math.log(x) for x in r) / len(r))
        st = plant_geo(rho0)
        refs = {Dr: plant_geo(rho0) for Dr in refs}
        Nc = closed_form_stop(rho0, bar, ddelta)
        expect = f"stop after h{Nc}" if Nc else "continue"
        print(f"planted: s_n = -1e-21 rho0^((n-15)/2), rho0 {rho0:.4e} (geometric mean of {len(r)} measured h15->h17 "
              f"ratios); closed form: {expect}")
    N, lines, last = evaluate(st, refs, bar, ddelta)
    print("\n".join(lines) if lines else "  no completed stage N >= 17 with N - 2 completed")
    verdict = f"stop after h{N}" if N else "continue"
    if mutate == "drop_last":
        if last is None:
            print("control drop_last: not applicable (no completed stage N >= 17 with N - 2 completed to drop)")
            return 0
        cut = N if N else max(st)
        st2 = {n: v for n, v in st.items() if cut is None or n < cut}
        N2, lines2, last2 = evaluate(st2, refs, bar, ddelta)
        v2 = f"stop after h{N2}" if N2 else "continue"
        w0 = (last["T_hi"] - last["T_lo"]) if last else math.inf
        w2 = (last2["T_hi"] - last2["T_lo"]) if last2 else math.inf
        print(f"drop_last: stages from h{cut} dropped")
        print("\n".join(lines2) if lines2 else "  no completed stage N >= 17 with N - 2 completed")
        changed = v2 != verdict
        widened = w2 > w0 or (last2 is None and last is not None) or (last2 and last and last2["T_hi"] > last["T_hi"])
        print(f"verdict {verdict} -> {v2}; tail spread {w0:.2e} -> {w2:.2e}: "
              f"{'changed' if changed else 'unchanged'}, {'widened' if widened else 'not widened'}")
        ok = changed or widened
        print(f"control drop_last: {'fired' if ok else 'DID NOT FIRE'}")
        return 0 if ok else 1
    L = max((n for n in st if n >= N0), default=None)
    if L is not None:
        ch = {"own": lsq_ratio(st, N0, L)}
        ch.update({f"D{Dr}": lsq_ratio(rs, N0, L + 2) for Dr, rs in refs.items()})
        v = [x for x in ch.values() if x is not None]
        if v:
            print(f"tail past h{L} (the last completed stage): {tail(st[L]['s'], min(v)):.3e} to "
                  f"{tail(st[L]['s'], max(v)):.3e} (rho {min(v):.4e} to {max(v):.4e}, a spread over the fit choices "
                  + ", ".join(f"{k} {x:.4e}" for k, x in ch.items() if x is not None)
                  + f"), plus the untaken pending {st[L]['p']:+.3e}")
    print(verdict)
    if expect is not None:
        ok = verdict == expect
        print(f"control {mutate}: expected {expect}, got {verdict}: {'fired' if ok else 'DID NOT FIRE'}")
        return 0 if ok else 1
    dur, targets = stage_times(root, folders)
    later = [n for n in range(N + 2, NMAX + 1, 2)] if N else []
    if later:
        for n in later:
            if n not in dur and n in st and n in targets:
                dur[n] = targets[n]  # the chain's last stage: its target evaluation, the whole of a stage with no step
        run = [n for n in later if n in dur]
        left = [n for n in later if n not in dur and n not in st]
        est = targets[max(targets)] if targets else None
        msg = f"stages h{later[0]}-h{later[-1]} can be dropped: "
        if run:
            msg += f"{sum(dur[n] for n in run) / 3600:.1f} h measured ({', '.join(f'h{n} {dur[n]} s' for n in run)})"
        if left:
            msg += (("; " if run else "") + f"{len(left)} not yet run, about {len(left) * est / 3600:.1f} h at "
                    f"{est} s each (the log's last target evaluation, h{max(targets)}; an estimate)") if est else ""
        print(msg)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
