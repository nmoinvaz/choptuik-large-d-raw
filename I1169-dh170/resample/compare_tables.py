"""Equal hashes between the ref tables (exact resample, numpy control, the stored Mac and Windows files) and between the
jets files, per M.

    python3 -I compare_tables.py <raw clone root>

Prints "equal/total" per pair and M; n/a where a file has no entry at that M. Exit 1 when the exact file differs from the
Mac or Windows file at M 48, 64, 80, or equals the numpy file at M 8, 16, 32, 96, 128, or differs from it at M 48, 64, 80.
"""
import json
import os
import sys

root = sys.argv[1]
R = os.path.join(root, "I1169-dh170")
ld = lambda *p: json.load(open(os.path.join(root, *p)))
new = ld("I1169-dh170", "resample", "ref_resample_exact.json")
num = ld("I1169-dh170", "resample", "ref_resample_numpy.json")
mac = ld("T81", "ref_main.json")
win = ld("T45-win", "scratch", "t45", "diag", "ref_new.json")


def eq(a, b, M):
    if M not in a or M not in b:
        return None
    ks = list(a[M])
    return sum(a[M][k] == b[M].get(k) for k in ks), len(ks)


bad = 0
print("ref table: equal hashes of 24 per M")
print(f"{'M':>4} {'new=numpy':>10} {'new=mac':>9} {'new=win':>9} {'mac=win':>9} {'numpy=mac':>10} {'numpy=win':>10}")
for M in sorted(new, key=int):
    row = [eq(new, num, M), eq(new, mac, M), eq(new, win, M), eq(mac, win, M), eq(num, mac, M), eq(num, win, M)]
    print(f"{M:>4} " + " ".join(f"{'n/a' if r is None else '%d/%d' % r:>{w}}" for r, w in zip(row, (10, 9, 9, 9, 10, 10))))
    own = int(M) in (48, 64, 80)
    if own:
        bad += row[0] != (24, 24)
        bad += any(r is not None and r != (24, 24) for r in row[1:3])
    else:
        bad += row[0][0] != 0

jn = ld("I1169-dh170", "resample", "jets_resample_exact.json")
jm = ld("I1169-dh170", "jets_md680", "jets_md680.json")
jo = ld("anm-mac", "jets_inputs", "jets_inputs.json")
print("\njets: equal hashes per M, and whether the plan and the input record equal")
print(f"{'M':>4} {'new=md680':>10} {'new=old6.4':>11} {'plan':>6} {'input':>6}")
for M in ("32", "48", "64"):
    a = sum(jn[M][k] == jm[M].get(k) for k in jn[M])
    b = sum(jn[M][k] == jo[M].get(k) for k in jn[M])
    pl = jn["plans"][M] == jm["plans"][M]
    ip = jn["inputs"][M] == jm["inputs"][M]
    print(f"{M:>4} {'%d/%d' % (a, len(jn[M])):>10} {'%d/%d' % (b, len(jn[M])):>11} {str(pl):>6} {str(ip):>6}")
sys.exit(1 if bad else 0)
