"""k19_diag.py DATADIR K18RECORDS: the rows of stage_real's third-amendment check, from the stored records (no rerun)."""
import json, sys
import numpy as np
sys.path.insert(0, '/home/nathan/Source/choptuik-1191/solver/inner_amp')
import planted_k14 as K14
data, k18 = sys.argv[1:3]
rd = lambda p: {r['name']: r for r in (json.loads(l) for l in open(p) if l.strip())}
new, noise, old = rd(data + '/planted_results_k19.jsonl'), rd(data + '/planted_noise_k19.jsonl'), rd(k18)
rec, ctl, o18 = new['N0 scan41J1250'], noise['N0 scan39J1000 sigma_0..18'], old['N0 scan37J1000']
for K in (17, 18):
    vn, vo, vc = K14.est_vector(rec, K), K14.est_vector(o18, K), K14.est_vector(ctl, K)
    rows = []
    for key in vn:
        vals = [K14.est_vector(noise[f'N0 noise seed={s}'], K).get(key) for s in range(20)]
        if None in (vn[key], vo.get(key), vc.get(key)) or any(v is None for v in vals):
            continue
        rms = float(np.sqrt(np.mean([(v - vc[key]) ** 2 for v in vals])))
        obs = abs(vn[key] - vo[key])
        rows.append((key, obs, rms, obs / rms if rms else (0.0 if obs == 0 else float('inf')), vn[key], vo[key]))
    print(f'K = {K}: {len(rows)} keys; rms == 0 on {sum(r[2] == 0 for r in rows)}; ratio > 3 on {sum(r[3] > 3 for r in rows)}')
    for r in sorted(rows, key=lambda r: -r[3])[:6]:
        print('   %-10s obs %.3e  rms %.3e  ratio %-8.3g  new %.17g old %.17g' % r)
    fin = [r for r in rows if r[2] > 0]
    print('   finite-rms rows: largest ratio %.3f (%s); smallest nonzero rms %.2e (%s)' % (max(r[3] for r in fin), max(fin, key=lambda r: r[3])[0], min(r[2] for r in fin), min(fin, key=lambda r: r[2])[0]))

print('--- the same rows against this machine\'s own control (the 960-bit sigma_0..18 through the harness) instead of the stored record')
for K in (17, 18):
    vn, vo, vc = K14.est_vector(rec, K), K14.est_vector(o18, K), K14.est_vector(ctl, K)
    dc = sorted(((abs(vc[k] - vo[k]), k) for k in vc if vc[k] is not None and vo.get(k) is not None), reverse=True)[:4]
    print(f'K = {K}: |control - stored N0 scan37J1000|, largest', [(f'{d:.1e}', k) for d, k in dc])
    rows = []
    for key in vn:
        vals = [K14.est_vector(noise[f'N0 noise seed={s}'], K).get(key) for s in range(20)]
        if None in (vn[key], vc.get(key)) or any(v is None for v in vals):
            continue
        rms = float(np.sqrt(np.mean([(v - vc[key]) ** 2 for v in vals])))
        obs = abs(vn[key] - vc[key])
        rows.append((key, obs, rms, obs / rms if rms else (0.0 if obs == 0 else float('inf'))))
    w = max(rows, key=lambda r: r[3])
    print(f'   largest ratio {w[3]:.3f} ({w[0]}: obs {w[1]:.2e}, rms {w[2]:.2e}); rows with rms 0: {[(r[0], r[1]) for r in rows if r[2] == 0]}')
