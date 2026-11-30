"""#1119 step 4, cut 2: predicted extra Jacobian memory of qd with n = 4 tangents at the far points.

    python3 far_points.py

extra = E x ks x T, with E = 46.7 KiB per series order per thread (macm3, D 1291, ks 2400, 4 threads, n = 4 against n = 1:
(919.0 - 480.9) MiB x 1024 / (4 x 2400)). A prediction: it assumes the extra is linear in ks and in the threads, as the
dd slope at ks 21000 predicted qd n = 8 at ks 2400 to 0.05%.

Base peaks are t5's (2026-11-30, 14:5x-15:2x UTC): dh170 and dh610 are systemd MemoryPeak (cgroup, page cache included, so an
upper bound on the process); dh610's process peak RSS is 20.7 GB; mm5 has no stored peak, so its base is step 3's 4-part model
(shared + T x per thread, horizon part only, GiB x 1.0737 = GB), at ks 50600.
"""
E = 46.7  # KiB per order per thread
GBPG = 2**30 / 1e9


def extra_gb(ks, t):
    return E * ks * t * 1024 / 1e9


print(f"E = {E} KiB/order/thread")
print(f"{'point':<9} {'machine':<7} {'ks':>6} {'T':>3} {'extra GiB':>9} {'extra GB':>8} {'base GB':>8} {'with n=4 GB':>11} {'RAM GB':>7} {'avail GB':>8}")
rows = (
    ("D 10000", "dh170", 10600, 8, 12.18, 31, 18),
    ("D 32000", "dh610", 32700, 6, 24.43, 62, 45),
    ("D 32000", "dh610 rss", 32700, 6, 20.73, 62, 45),
)
for name, mach, ks, t, base, ram, av in rows:
    x = extra_gb(ks, t)
    print(f"{name:<9} {mach:<7} {ks:>6} {t:>3} {x / GBPG:9.2f} {x:8.2f} {base:8.2f} {base + x:11.2f} {ram:>7} {av:>8}")
# mm5: model base, horizon part only
ks, t = 50600, 10
for label, per, sh in (("rings", 58.7, 16.8), ("rings+window", 41.1, 17.7)):
    base = (sh + t * per) * ks * 1024 / 1e9
    x = extra_gb(ks, t)
    print(f"{'D 50000':<9} {'mm5 ' + label:<7} {ks:>6} {t:>3} {x / GBPG:9.2f} {x:8.2f} {base:8.2f} {base + x:11.2f} {48:>7} {44:>8}")
x = extra_gb(100600, 8)
print(f"D 100000 win2: extra {x / GBPG:.2f} GiB = {x:.2f} GB against a minimum commit headroom of 26.2 GB: short by {x - 26.2:.1f} GB")
