"""Form S's residual at a saved state with the centre series cut to kc = 0, 1, 2, from the hpkernel this Python loads:
the rows saved per kc, or the kc whose solver panics. Pass (written before the run): the fixed branch saves all three
and its rows equal main's, bit for bit at kc 0 and 1 (no order of the recursion runs) and in all but the centre block
at kc 2; control: the unfixed branch panics at kc 0.

    python3 fs_kc.py HPDIR STATE OUT.npz
    python3 fs_kc.py diff A.npz B.npz
"""
import sys

import numpy as np


def save(hpdir, state, out):
    sys.path.insert(0, hpdir)
    import mpmath as mp
    from form_s import make_solver_s
    from octo_corrector import load_o

    z8, m = load_o(state)
    with mp.workdps(60):
        D = mp.mpf(m["D_str"])
    z = [np.ascontiguousarray(z8[q]) for q in range(8)]
    res = {}
    for kc in (0, 1, 2):
        try:
            s = make_solver_s(D, int(m["M"]), list(m["nodes"]), kfreeze=int(m.get("kfreeze", 3)), kt=int(m["kt"]),
                              kc=kc, ks=int(m["ks"]), threads=4, segs=m["segs"], mob=0.0)
            res[f"kc{kc}"] = np.array([np.asarray(f) for f in s.residual_s(z, 0)])
            print(f"kc {kc}: {res[f'kc{kc}'].shape[1]} rows", flush=True)
        except BaseException as e:  # a Rust panic arrives as pyo3's PanicException, a BaseException
            print(f"kc {kc}: panicked: {type(e).__name__}: {str(e)[:160]}", flush=True)
    np.savez(out, M=int(m["M"]), **res)


def diff(a_path, b_path):
    a, b = np.load(a_path), np.load(b_path)
    M = int(a["M"])
    for kc in (0, 1, 2):
        t = f"kc{kc}"
        if t not in a.files or t not in b.files:
            print(f"{t}: missing in {'A' if t not in a.files else 'B'}")
            continue
        same = [np.array_equal(a[t][:, i], b[t][:, i]) for i in range(a[t].shape[1])]
        off = [i for i, s in enumerate(same) if not s]
        print(f"{t}: {sum(same)} of {len(same)} rows bit-identical; differing rows "
              f"{'none' if not off else f'{off[0]}..{off[-1]} (centre block 0..{3 * M - 1})'}")


if __name__ == "__main__":
    if sys.argv[1] == "diff":
        diff(sys.argv[2], sys.argv[3])
    else:
        save(sys.argv[1], sys.argv[2], sys.argv[3])
