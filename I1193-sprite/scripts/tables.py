import json, csv, glob, numpy as np
R = '/home/sprite/out1193/results/'
E1 = {  # D: (e1 json stem, e2 json stem)
 4.0: ('d4hm_p1_D4.0000_M128', 'd4hm_p1_D4.0000_M128'),
 3.7: ('highm15_D3.7000_M256', 'highm15_D3.7000_M256'),
 3.5: ('lowDmac15_D3.5000_M160', 'lowDmac15_D3.5000_M160'),
 3.1: ('lowDhm_x0.000313-0.95_D3.1000_M320', 'lowDhm_x0.000313-0.95_D3.1000_M320'),
 3.05: ('lowDhm_x0.000157-0.975_D3.0500_M384', 'lowDhm_x0.000157-0.975_D3.0500_M384'),
 3.045: ('lowDhm_x0.000157-0.975_D3.0450_M384', 'lowDhm_x0.000157-0.975_D3.0450_M384'),
 3.0425: ('pilot_D3.0425_M320', 'pilot_D3.0425_M320'),
 3.04: ('p5s_D3.0400_M320', 'p5s_D3.0400_M320'),
}
sig = {}
for r in csv.DictReader(open(R + 'sigma.csv')):
    sig[(round(float(r['D']), 5), int(r['M']))] = r
def pooled_win(fields):
    return np.array([fields[nm]['ds'] for nm in 'UVcX']).min(axis=0)
print('### E1 + E2 per D')
print('| D | state (M) | centre radius x_c (DS; LS3) | bracket by nodes | horizon rho_w (raw; clean) | horizon edge x (raw; clean) | margin x_c - edge | valley x_v | valley gap | min B (x, th) | B_min/(D-3) | B_h/(D-3) | c0 range | qS max |')
for D, (a, b) in E1.items():
    e1 = json.load(open(R + 'e1_%s.json' % a)); e2 = json.load(open(R + 'e2/%s.json' % b))
    c = e1['centre']; h = e1['horizon']['raw']; hc = e1['horizon']['clean']
    cw = np.sqrt(pooled_win(c['fields'])); 
    # brackets by nodes: converged if last_term < 1e-6 of max term and err < 1e-3
    cn = [(r['x'], r['err']['U'] < 1e-3) for r in c['nodes']]
    cok = max([x for x, g in cn if g], default=None); cfail = min([x for x, g in cn if not g], default=None)
    hn = [(r['x'], r['err']['U'] < 1e-3) for r in h['nodes']]
    hok = min([x for x, g in hn if g], default=None); hfail = max([x for x, g in hn if not g and (hok is None or x < hok)], default=None)
    vx = ('%.5f' % e2['valley_x']) if e2['valley_x'] else 'n/m'
    vg = ('%.3e' % e2['valley_gap_grid']) if e2['valley_gap_grid'] is not None else 'n/m'
    print('| %.4f | %s (M %d) | %.5f; %.5f | conv %s / div %s | %.4f; %.4f | %.4f; %.4f | %.4f | %s | %s | %.5f (%.5f, th %d) | %.4f | %.3f..%.3f | %.4f..%.4f | %.3g |' % (
        D, a.split('_')[-2] if False else e1['path'][:-4], e1['M'], c['rho_x_ds'], c['rho_x_ls3'], ('%.6g' % cok) if cok else '-', ('%.6g' % cfail) if cfail else '-',
        h['rho_w_ds'], hc['rho_w_ds'], np.sqrt(max(0, 1 - h['rho_w_ds'])), np.sqrt(max(0, 1 - hc['rho_w_ds'])), e1['overlap']['raw']['margin_x'], vx, vg,
        e2['Bmin'], e2['Bmin_x'], e2['Bmin_theta_index'], e2['Bmin_over_eps'], e2['Bh_min_over_eps'], e2['Bh_max_over_eps'], e2['c0_min'], e2['c0_max'], e2['qS_max']))
print()
print('### sigma per D')
for D, (a, b) in E1.items():
    e1 = json.load(open(R + 'e1_%s.json' % a)); r = sig[(round(D, 5), e1['M'])]
    print('| %.4f | %d | %.4f | %.4f | %.5f | %s %s %s | %s | %s |' % (D, e1['M'], float(r['omega']), float(r['gbar']), float(r['Re_sigma']), r['Im_sigma_j1'], r['Im_sigma_j3'], r['Im_sigma_j5'], r['dist_to_int'], r['smin_A_k0..8'].split()[0:0] or ' '.join(r['smin_A_k0..8'].split()[:3])))
