# dinf_decomp.py: the 48 fits of hp/dinf_budget.py's output split by fit choice (read from the output file, no refit)
import re, collections, statistics, sys
fits = []
for line in open(sys.argv[1], encoding='utf-8'):
    m = re.match(r"D (\d+)\.\.([\d.]+)\s+(clean|all)\s+(1/D|1/n)\s+N \d+\s+(.*?)\s+floor", line)
    if not m: continue
    lo, hi, cl, mod, rest = m.groups()
    if hi == '45': continue
    for rank, (d, v, _) in enumerate(re.findall(r"(\d+):([\d.]+)(\+)", rest)):
        fits.append(dict(model=mod, lo=lo, hi=hi, clean=cl, rank=rank, deg=d, v=float(v)))
print(len(fits), 'fits;', f"range {min(f['v'] for f in fits):.9f} .. {max(f['v'] for f in fits):.9f}", f"spread {max(f['v'] for f in fits) - min(f['v'] for f in fits):.2e}")
for dim in ('model', 'lo', 'hi', 'clean', 'rank'):
    levels = collections.defaultdict(list)
    for f in fits: levels[f[dim]].append(f['v'])
    cen = {k: statistics.mean(v) for k, v in levels.items()}
    print(f"{dim:6s} range of the level means {max(cen.values()) - min(cen.values()):.2e}; spread within each level " + ', '.join(f"{k}:{max(v) - min(v):.1e}" for k, v in levels.items()))
for f in sorted(fits, key=lambda f: -f['v'])[:5]: print('top', f)
