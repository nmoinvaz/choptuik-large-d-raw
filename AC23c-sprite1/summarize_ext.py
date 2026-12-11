"""Assemble the deliverables from the raw run files in ~/outac23c:
   ks_continuation_ext.csv      profile,D,z,A,rel_diff_110_150      (rows at round D, atD_p2.jsonl; rel_diff is of the precision pair in
                                ks_continuation_ext_pairs.csv)
   ks_continuation_ext_grid.csv the u = ln z grid rows (D free, z fixed)
   ks_eig_D.csv                 profile,D,real zeros of Delta in (-0.5,4),winding count of Re lam > 0, ...
"""
import json, csv, os, sys, math
from flint import arb, ctx
ctx.prec = 300
O = os.path.expanduser('~/outac23c')
EIG = sys.argv[1] if len(sys.argv) > 1 else 'eig2'
rows = {}
for l in open(O + '/atD_p2.jsonl'):
    r = json.loads(l); rows[r['D']] = r
with open(O + '/ks_continuation_ext.csv', 'w', newline='') as fh, open(O + '/ks_continuation_ext_pairs.csv', 'w', newline='') as fp:
    w, wp = csv.writer(fh), csv.writer(fp)
    w.writerow(['profile', 'D', 'z', 'A', 'rel_diff_110_150']); wp.writerow(['profile', 'D', 'bits_1', 'bits_2', 'X_1', 'X_2', 'rel_diff_z', 'u_ln_z'])
    for D in sorted(rows, key=float):
        r = rows[D]
        w.writerow([r['profile'], D, r['z'], arb(r["A_full"]).str(30, radius=False), r['rel_diff_p1_p2']])
        wp.writerow([r['profile'], D, r['precs'][0], r['precs'][1], r['X'][0], r['X'][1], r['rel_diff_p1_p2'], arb(r['u']).str(15, radius=False)])
with open(O + '/ks_continuation_ext_grid.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['profile', 'D', 'z', 'A', 'rel_diff_D_pair', 'bits_1', 'bits_2', 'u_ln_z', 'dD_du'])
    for l in open(O + '/grid_p2.jsonl'):
        r = json.loads(l)
        w.writerow([r['profile'], arb(r['D']).str(25, radius=False), r['z'], arb(r['A']).str(25, radius=False), r['rel_diff_D'], r['precs'][0], r['precs'][1], r['u'], r['dDdu']])
# eigenvalues: one row per D from the eig runs (last run of a D wins)
runs = {}
for l in open(O + '/%s/eig_runs.jsonl' % EIG):
    r = json.loads(l)
    if 'nodes' in r:
        runs[r['D']] = dict(r, wind={})
    elif r.get('tag'):
        D = r['tag'].split('_')[0][1:]
        runs[D]['wind'][r['tag'].split('_', 1)[1]] = r
with open(O + '/ks_eig_D.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['profile', 'D', 'real_zeros_of_Delta_in_(-0.5,4)', 'winding_count_Re_lam_gt_0', 'winding_count_Re_lam_gt_-0.2', 'winding_count_strip_(-0.2,0)',
                'sturm_nodes_at_0', 'max_dist_of_winding_from_integer', 'ratio_a_lam1', 'table_bits', 'X', 'steptol'])
    for D in sorted(runs, key=float):
        r = runs[D]; wd = r['wind']
        w.writerow(['2', D, ' '.join('%.12g' % z for z in r['real_zeros'] if z < 4), wd['re_gt_0']['count'], wd['full']['count'], wd['strip']['count'],
                    r['nodes']['0.0'], '%.2g' % max(abs(v['winding'] - v['count']) for v in wd.values()), '%.2g' % r['circle_ratio_a'], r['prec'], r['X'], r.get('steptol', '')])
print('ok', len(rows), 'atD rows,', len(runs), 'eig rows')
