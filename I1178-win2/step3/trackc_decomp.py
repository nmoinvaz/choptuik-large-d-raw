# trackc_decomp.py: which fits set h of track C's estimate at D 250, 300, 400 and the limit (by variable, K, D_min)
import sys, os, collections
sys.path.insert(0, 'D:/choptuik-i1178g/hp'); os.chdir('D:/choptuik-i1178g/hp')
import track_c as T
real = T.load_real()
fits = T.all_fits(real)
D0, used = T.levels(fits)
print('D0', D0, len(used), 'used')
for D in (250, 300, 400, 'inf'):
    ref = used[0]['ev'](D)
    vals = [(float(f['ev'](D) - ref), f) for f in used]
    vs = sorted(v for v, _ in vals)
    h = (vs[-1] - vs[0]) / 2
    print(f"D {D}: h {h:.3e}")
    lo = min(vals, key=lambda t: t[0]); hi = max(vals, key=lambda t: t[0])
    print('   low ', lo[1]['var'], 'K', lo[1]['K'], 'Dmin', lo[1]['dmin'], f"{lo[0]:+.3e}", ' high ', hi[1]['var'], 'K', hi[1]['K'], 'Dmin', hi[1]['dmin'], f"{hi[0]:+.3e}")
    for dim in ('var', 'K', 'dmin'):
        g = collections.defaultdict(list)
        for v, f in vals: g[f[dim]].append(v)
        print(f"   by {dim:4s}: " + ", ".join(f"{k}: n{len(x)} range {max(x) - min(x):.2e}" for k, x in sorted(g.items(), key=lambda t: str(t[0]))))
    # h without the single most extreme fit, and with D_min 20 only
    srt = sorted(vals, key=lambda t: t[0])
    for name, sub in (('without the lowest fit', srt[1:]), ('without the highest fit', srt[:-1]), ('without both', srt[1:-1]),
                      ('D_min 20 only', [t for t in vals if t[1]['dmin'] == 20]), ('D_min 10 only', [t for t in vals if t[1]['dmin'] == 10])):
        x = [v for v, _ in sub]
        if len(x) >= 2: print(f"   h {name}: {(max(x) - min(x)) / 2:.2e} ({len(x)} fits)")
