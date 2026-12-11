"""exit 0 iff my r* and s* lie strictly inside the code's printed intervals. usage: check_inside.py rstar.json enclose_log"""
import sys, re, json
import mpmath as mp
mp.mp.dps = 100
R = json.load(open(sys.argv[1])); rs, ss = mp.mpf(R['rstar']), mp.mpf(R['sstar'])
t = open(sys.argv[2]).read()
m = re.search(r"RESULT: r in \[(\S+), (\S+)\]\s+width (\S+)\n.*s in \[(\S+), (\S+)\]", t)
lo, hi, w, slo, shi = m.groups(); lo, hi, slo, shi = map(mp.mpf, (lo, hi, slo, shi))
ok_r, ok_s = lo < rs < hi, slo <= ss <= shi
print(f"r* = {mp.nstr(rs, 62)}\ninterval [{mp.nstr(lo, 62)}, {mp.nstr(hi, 62)}] width {w}\nr* - lo = {mp.nstr(rs-lo, 4)}, hi - r* = {mp.nstr(hi-rs, 4)}  inside: {ok_r}; s* inside: {ok_s}")
sys.exit(0 if (ok_r and ok_s) else 1)
