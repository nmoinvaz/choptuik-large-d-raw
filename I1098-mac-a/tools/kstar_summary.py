"""The k* stage's summary (#1098): the first-order bound on Delta at kfree K before and after the k* system's
re-converge, as kstar.json for ladder_record.py --kstar_json.

    python3 kstar_summary.py TAIL_LOG.jsonl K GAIN OUT.json [RECONV_LOG.jsonl START.npz]
    python3 kstar_summary.py --fbefore TAIL_LOG.jsonl K

TAIL_LOG: the tail's release_ls.jsonl, whose record of harmonic K gives F_before (the target system's |F| at the h<K>
state). bound_before = GAIN x F_before. RECONV_LOG (release_ls at kmax KM from START, the h<K> state): F_after is
its last target |F| (the release record's, or the last accepted step's), shift its Delta minus START's, and
bound_after = GAIN x F_after + |shift| (the bound at the re-converged state plus the move from the state the point's
later harmonics started from).

v2 (2026-12-04): the record of K is its release record (done), or, when release_ls ended K at its Delta floor (the
pending dDelta fell by less than 10x at a target |F| below --tol: done false, ddelta_floor, harmonic K "not released",
D 50000's h15), the last such record. Its F is the |F| of the state release_ls saved as release_ls_h<K>_D<D>.npz after
the last accepted step, the same state the re-converge starts from. kstar.json says which (F_before_record).
"""
import json
import sys


def records(path):
    with open(path) as fh:
        return [json.loads(line) for line in fh if line.strip()]


def f_before(recs, k):
    """(F, how) of harmonic k's last release or Delta-floor record; SystemExit when it has neither."""
    cand = [r for r in recs if r.get("harm") == k and (r.get("done") or (r.get("done") is False and "ddelta_floor" in r))]
    if not cand:
        raise SystemExit(f"no release record of h{k}")
    r = cand[-1]
    return float(r["F"]), ("release" if r.get("done") else f"Delta floor at outer {r['outer']}, not released")


def main():
    a = sys.argv[1:]
    if a and a[0] == "--fbefore":
        F, how = f_before(records(a[1]), int(a[2]))
        print(f"{F!r} {how}")
        return
    from mpmath import mp
    from octo_corrector import delta_digits, load_o

    tail, k, gain, out = a[0], int(a[1]), float(a[2]), a[3]
    mp.dps = 50
    try:
        Fb, how = f_before(records(tail), k)
    except SystemExit as e:
        raise SystemExit(f"{tail}: {e}")
    res = dict(kstar=k, gain=gain, F_before=Fb, F_before_record=how, bound_before=gain * Fb,
               rule="re-converge when gain x F_before > 1e-27", reconv=False)
    if len(a) > 4:
        rc = records(a[4])
        d0 = mp.mpf(delta_digits(load_o(a[5])[0], 40))
        acc = [r for r in rc if r.get("accepted") and "Delta" in r]
        done = [r for r in rc if r.get("done")]
        Fa = done[-1]["F"] if done else (acc[-1]["F_new"] if acc else None)
        d1 = mp.mpf(acc[-1]["Delta"]) if acc else d0
        if Fa is not None:
            sh = float(d1 - d0)
            res.update(reconv=True, released=bool(done), F_after=float(Fa), Delta_start=mp.nstr(d0, 40),
                       Delta_after=mp.nstr(d1, 40), shift=sh, bound_after=gain * float(Fa) + abs(sh))
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res), flush=True)


if __name__ == "__main__":
    main()
