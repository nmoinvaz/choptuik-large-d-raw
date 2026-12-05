import json, glob, sys, numpy as np
rows = []
for f in sorted(glob.glob('/home/sprite/out1193/results/e1_*.json')):
    r = json.load(open(f)); c = r['centre']; hr = r['horizon']['raw']; hc = r['horizon']['clean']
    sp = np.sqrt(np.array(c['rho_z_spread']))
    rows.append((r['D'], r['M'], r['path'], r['beta_p1'], r['rho_x_strip_pred'], c['rho_x_ds'], c['rho_x_ls3'], sp[0], sp[1],
                 np.sqrt(max(0, 1-hr['rho_w_ds'])), np.sqrt(max(0, 1-hc['rho_w_ds'])), hr['rho_w_ds'], hc['rho_w_ds'], r['overlap']['raw']['margin_x']))
rows.sort(key=lambda t: (-t[0], t[1]))
print('%-7s %4s %6s %9s | %9s %9s %9s %9s %9s | %7s %7s %7s %7s | %8s' % ('D', 'M', 'beta', 'x_strip', 'x_c DS', 'x_c LS3', 'win min', 'win max', '', 'edge raw', 'edge cln', 'rho_w r', 'rho_w c', 'margin'))
for t in rows:
    print('%-7.4f %4d %6.4f %9.3e | %9.3e %9.3e %9.3e %9.3e | %8.4f %8.4f %7.4f %7.4f | %8.4f   %s' % (t[0], t[1], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11], t[12], t[13], t[2]))
