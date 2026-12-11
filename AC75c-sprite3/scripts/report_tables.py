# markdown tables for REPORT.md from counts/*.json (reads them directly)
import json, glob, os, re, sys
C = '/home/sprite/outac75c/counts/'
def load(name):
    p = C + name + '.json'
    if not os.path.exists(p) or os.path.getsize(p) == 0: return None
    d = json.loads(open(p).read().strip().splitlines()[-1]); ex = open(C + name + '.exit').read().strip() if os.path.exists(C + name + '.exit') else '?'
    d['exit'] = ex; return d
def cell(d):
    if d is None: return 'not run'
    return '%d%s' % (d['count'], '' if (d['ok'] and d['exit'] == '0') else ' (ok=%s, exit %s)' % (d['ok'], d['exit']))
print('## r3 counts, l = 7..16, 20, 24, 32, 40')
print('| l | [0.003,6]x[-6,6] res 1 | res 2 | [0.1,10]x[-10,10] res 1 | evals (res 1) | largest phase step |')
print('|---|---|---|---|---|---|')
for l in list(range(7, 17)) + [20, 24, 32, 40]:
    a = load('n3_l%d_thin_r1' % l) or (load('pilot_l40_r3') if l == 40 else None)
    print('| %d | %s | %s | %s | %s | %s |' % (l, cell(a), cell(load('n3_l%d_thin_r2' % l)), cell(load('n3_l%d_wide10_r1' % l)), a['evals'] if a else '', round(a['max_phase_step'], 3) if a else ''))
print()
print('## r3 widening: tiles [0.003,6] x [a,b] (upper half; the lower half is the mirror), base = [0.003,6] x [-6,6]')
tiles = [(6, 10), (10, 14), (14, 20), (20, 30), (30, 40)]
print('| l | base | ' + ' | '.join('[%d,%d]' % t for t in tiles) + ' | total X=10 / 14 / 20 / 30 / 40 |')
print('|---|---|' + '---|' * len(tiles) + '---|')
for l in (1, 3, 6):
    b = load('n3_l%d_thin_r1' % l); ts = [load('n3_l%d_tile_%d_%d_r1' % (l, a, c)) for a, c in tiles]
    tot = []; run = b['count'] if b else None
    for t in ts:
        if run is not None and t is not None and t['ok']: run += 2 * t['count']; tot.append(str(run))
        else: tot.append('n/a'); run = None
    print('| %d | %s | %s | %s |' % (l, cell(b), ' | '.join(cell(t) for t in ts), ' / '.join(tot)))
print()
for name in ('n3_l3_tile_re6_14_im0_20_r1',):
    print(name, cell(load(name)))
print()
print('## r5 counts, l = 1..16 (and extras)')
print('| l | [0.003,6]x[-6,6] res 1 | res 2 | [0.1,10]x[-10,10] res 1 | [0.003,6]x[6,14] res 1 | evals (res 1) |')
print('|---|---|---|---|---|---|')
for l in list(range(1, 17)) + [20, 24]:
    a = load('n5_l%d_thin_r1' % l)
    print('| %d | %s | %s | %s | %s | %s |' % (l, cell(a), cell(load('n5_l%d_thin_r2' % l)), cell(load('n5_l%d_wide10_r1' % l)), cell(load('n5_l%d_tile_6_14_r1' % l)), a['evals'] if a else ''))
print()
print('## r3, boxes with Re lam < 0.003 (A3), and wide-Im tiles of l = 16, 40')
print('| run | box | count | ok / exit | evals |')
print('|---|---|---|---|---|')
for name, box in (('n3_l7_neg_r1', '[-0.5,0.003]x[-6,6]'), ('n3_l8_neg_r1', '[-0.5,0.003]x[-6,6]'), ('n3_l10_neg_r1', '[-1,0.003]x[-6,6]'), ('n3_l24_pairbox_r1', '[-4.5,0.003]x[-6,6]'), ('n3_l40_pairbox_r1', '[-9,0.003]x[-6,6]'),
                  ('n3_l24_negband_a_r1', '[-0.5,0.003]x[-6,6]'), ('n3_l40_negband_a_r1', '[-0.5,0.003]x[-6,6]'), ('n3_l40_negband_b_r1', '[-3,-0.5]x[-6,6]'),
                  ('n3_l16_tile_6_14_r1', '[0.003,6]x[6,14]'), ('n3_l16_tile_14_30_r1', '[0.003,6]x[14,30]'), ('n3_l16_tile_30_50_r1', '[0.003,6]x[30,50]'),
                  ('n3_l40_tile_6_14_r1', '[0.003,6]x[6,14]'), ('n3_l40_tile_14_30_r1', '[0.003,6]x[14,30]'), ('n3_l40_tile_30_50_r1', '[0.003,6]x[30,50]')):
    d = load(name)
    print('| %s | %s | %s | %s | %s |' % (name, box, d['count'] if d else 'not run', ('%s / %s' % (d['ok'], d['exit'])) if d else '', d['evals'] if d else ''))
print()
print('## controls K2 (planted zeros)')
print('| run | profile, l | box | planted | expected | count | ok / exit |')
print('|---|---|---|---|---|---|---|')
K2 = [('K2_n3_l7_out', 'r3 l=7', '[0.003,6]x[-6,6]', '7 (real, outside)', 0), ('K2a_n3_l7_real', 'r3 l=7', '[0.003,6]x[-6,6]', '2 (real)', 1), ('K2b_n3_l7_tile', 'r3 l=7', '[0.003,6]x[0,6] tile', '2+1i', 1),
      ('K2c_n3_l7_pair', 'r3 l=7', '[0.003,6]x[-6,6]', '2+-1i', 2), ('K2d_n3_l3_real', 'r3 l=3', '[0.003,6]x[-6,6]', '1 (real)', 3), ('K2e_n3_l3_tile_none', 'r3 l=3', '[0.003,6]x[0,6] tile', 'none', 1),
      ('K2f_n3_l3_tile_in', 'r3 l=3', '[0.003,6]x[0,6] tile', '1+2i', 2), ('K2g_n3_l3_tile_out', 'r3 l=3', '[0.003,6]x[0,6] tile', '7+1i (outside)', 1),
      ('K2_n5_l7_real', 'r5 l=7', '[0.003,6]x[-6,6]', '2 (real)', 1), ('K2_n5_l6_tile_in', 'r5 l=6', '[0.003,6]x[0,6] tile', '1+2i', 2), ('K2_n5_l3_real', 'r5 l=3', '[0.003,6]x[-6,6]', '1 (real)', 5),
      ('K2_n3_l7_in', 'r3 l=7', '[0.003,6]x[-6,6]', '2+1i (flawed design)', 1), ('K2_n3_l3_in', 'r3 l=3', '[0.003,6]x[-6,6]', '1+2i (flawed design)', 3)]
for name, pl, box, plant, exp in K2:
    d = load(name)
    print('| %s | %s | %s | %s | %s | %s | %s |' % (name, pl, box, plant, exp, d['count'] if d else 'not run', ('%s / %s' % (d['ok'], d['exit'])) if d else ''))
