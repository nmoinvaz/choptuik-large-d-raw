"""#1119 step 4, cut 1: peak memory of the horizon columns against the columns in flight C, from two profiles.

    python3 cut1_model.py OUTDIR [--ks=KS] [--state=S20]

OUTDIR holds the allocator profiles (hp/src/memprof.rs: allocations of at least 1 MiB) of ks_memcols.py on two horizon
columns at two threads, one with --cif=0 (both columns in flight) and one with --cif=1:

    cifhz_<state>_t2_ks<ks>_c0_ks<ks>_t2.json, cifhz_<state>_t2_ks<ks>_c1_ks<ks>_t2.json
    (the driver's names; the copies in I1119-macbook-air-m3/out/ drop the doubled suffix: cifhz_<state>_t2_ks<ks>_c<C>.json)

peak(C) = shared + min(C, T) x per column, with C = 0 meaning T. The two rows give both terms, each linear in ks, so
the table scales them to the larger ks and T = 8. Only the horizon part is modeled: the Jacobian's matrix and the other
columns come on top (step 3's --base).
"""
import json
import os
import sys

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
outdir = pos[0]
ks = int(opt.get("ks", 21000))
state = opt.get("state", "S20")


def peak(c):
    base = f"cifhz_{state}_t2_ks{ks}_c{c}"
    path = next(p for p in (os.path.join(outdir, base + ".json"), os.path.join(outdir, f"{base}_ks{ks}_t2.json"))
                if os.path.exists(p))
    j = json.load(open(path))
    return j["table"]["peak"] / 2**20, j["seconds"]


(p0, s0), (p1, s1) = peak(0), peak(1)
per = p0 - p1  # MiB per column in flight: two in flight at C = 0, one at C = 1
sh = p1 - per
print(f"{state} ks {ks}, two threads, two columns: C=0 {p0:.0f} MiB {s0:.0f} s, C=1 {p1:.0f} MiB {s1:.0f} s "
      f"({100 * (p1 - p0) / p0:+.1f}% peak, {100 * (s1 - s0) / s0:+.1f}% time)")
print(f"per column {per:.0f} MiB = {per * 1024 / ks:.1f} KiB/order, shared {sh:.0f} MiB = {sh * 1024 / ks:.1f} KiB/order")
print()

LIMIT_GB = 95.0  # win2, decimal GB
LIMIT = LIMIT_GB * 1e9 / 2**30  # GiB
T = 8
print(f"peak of the horizon part at T = {T}, GiB (win2 holds {LIMIT_GB:.0f} GB = {LIMIT:.1f} GiB)")
print(f"{'ks':>7} " + " ".join(f"{'C=' + str(c):>7}" for c in (1, 2, 4, 8)) + f"  {'C=0':>7}  largest C under {LIMIT_GB:.0f} GB")
for k in (51000, 100000, 190000):
    row = []
    for c in (1, 2, 4, 8):
        row.append((sh + min(c, T) * per) * k / ks / 1024)
    best = max((c for c in range(1, T + 1) if (sh + c * per) * k / ks / 1024 < LIMIT), default=0)
    print(f"{k:7d} " + " ".join(f"{g:7.1f}" for g in row) + f"  {row[-1]:7.1f}  {best or 'none'}")
