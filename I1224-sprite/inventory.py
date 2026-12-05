import re, subprocess, sys
files = [l.strip() for l in open('/home/sprite/out1224/files_by_name.txt')]
tab = re.compile(r'delta_all|delta_qd|delta_series|delta_replaced|ladder_fit_band|delta_dd_lowD|delta_dd|delta_pinned_qd|delta_kf21|delta_fits|delta_err_terms|delta_published_compare')
dp = re.compile(r'float\(\s*[\w\.]+(\[|\.get\()\s*f?[\'"]D[\'"]|\[[\'"]D[\'"]\]|D_str|Decimal|Fraction|\bfloat\(\s*\w*D\w*\s*\)|get\([\'"]D[\'"]|\(\s*r\[0\]\s*\)')
for f in files:
    L = open(f, encoding='utf-8', errors='replace').read().splitlines()
    t = [(i+1, l.strip()) for i, l in enumerate(L) if tab.search(l)]
    d = [(i+1, l.strip()) for i, l in enumerate(L) if dp.search(l)]
    print(f"### {f}  tabs={len(t)} dparse={len(d)}")
    for i, l in t[:4]: print(f"  T{i}: {l[:150]}")
    for i, l in d[:8]: print(f"  D{i}: {l[:150]}")
