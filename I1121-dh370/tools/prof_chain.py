#!/usr/bin/env python3
"""#1121 (b): owner chains of the running threads outside mullow, from prof_stacks.py's parsing.

    python3 prof_chain.py SAMPLES [SAMPLES ...] [--depth 3] [--top 25]

Each running thread outside `series::mullow` gets a chain: its innermost `depth` distinct owner frames (_hpkernel, multishoot,
multidouble; not lane or SIMD helpers), innermost first. The table counts chains. A second table counts the threads that have
each of the named phase frames anywhere on the stack.
"""
import collections
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import prof_stacks as ps

PHASES = ("taylor_coeffs_s", "solve_lanes_refine_t", "Relaxed::sum", "Relaxed::step", "horizon_mob", "dmat_apply", "taylor_step",
          "block_state_at", "taylor_path", "Shooting::residual", "residual_s")


def owners(fr):
    keep = [y.lstrip("_") for y in ps.OWNER]
    out = []
    for x in fr:
        if x.split("::")[0].lstrip("_") in keep and not ps.HELPER.search(x) and (not out or out[-1] != x):
            out.append(x)
    return out


def main():
    argv = sys.argv[1:]
    depth, top = 3, 25
    for flag in ("--depth", "--top"):
        if flag in argv:
            i = argv.index(flag)
            val = int(argv[i + 1])
            if flag == "--depth":
                depth = val
            else:
                top = val
            del argv[i:i + 2]
    chains, phase = collections.Counter(), collections.Counter()
    run = out = 0
    route = collections.Counter()
    for p in argv:
        for smp in ps.samples(p):
            for fr in smp:
                if not fr or len(fr) < 3 and not any(x for x in fr):
                    continue
                if any(any(w in x for w in ps.IDLE) for x in fr[:3]) or fr[0].startswith("_start"):
                    continue
                run += 1
                if any("series::mullow" in x for x in fr):
                    route["ntt" if any("pair_ntt" in x or "series::ntt::" in x for x in fr) else "f64"] += 1
                    continue
                out += 1
                chains[" < ".join(o.replace("multidouble::", "md::").replace("_hpkernel::", "hp::") for o in owners(fr)[:depth])] += 1
                for ph in PHASES:
                    if any(ph in x for x in fr):
                        phase[ph] += 1
    print(f"running {run}, outside mullow {out} ({100 * out / max(run, 1):.1f}%)\n")
    inm = route["ntt"] + route["f64"]
    print(f"inside mullow {inm} ({100 * inm / max(run, 1):.1f}% of running): NTT route {route['ntt']} ({100 * route['ntt'] / max(run, 1):.1f}%), f64 route {route['f64']} ({100 * route['f64'] / max(run, 1):.1f}%)\n")
    print("| owner chain (innermost first) | samples | share of outside | share of running |\n|---|---|---|---|")
    for c, n in chains.most_common(top):
        print(f"| `{c[:170]}` | {n} | {100 * n / max(out, 1):.1f}% | {100 * n / max(run, 1):.1f}% |")
    print("\n| phase frame on the stack | samples | share of outside | share of running |\n|---|---|---|---|")
    for ph, n in phase.most_common():
        print(f"| `{ph}` | {n} | {100 * n / max(out, 1):.1f}% | {100 * n / max(run, 1):.1f}% |")


if __name__ == "__main__":
    main()
