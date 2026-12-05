import csv, json
st = list(csv.DictReader(open('/home/sprite/out1216/states.csv')))
n8 = {(round(float(r['D']), 6), int(r['M'])): r for r in csv.DictReader(open('/home/sprite/out1216/r8_node_wall.csv'))}
calls = list(csv.DictReader(open('/home/sprite/out1216/calls.csv')))
rows = []
for s in st:
    if s['converged'] != 'True': continue
    nc = [c for c in calls if c['file'] == s['file'] and c['it'] != '0' and c['t_jac']]
    if len(nc) == 0: continue
    f = s['file'].split('/')[-1]
    D = float(s['D']); M = int(s['M'])
    own = s['own_plan'] or '-'
    mt = sum(float(c['t_jac']) for c in nc)/len(nc)
    fs = float(s['F_start']) if s['F_start'] else float('nan')
    r8 = n8.get((round(D, 6), M))
    rows.append((M, -D, f"| {M} | {D:g} | {s['A']} | {fs:.2e} | {len(nc)} | {s['steps_tilted']} | {own} | {float(s['final_margin'] or s['margin_min']):.2e} | {float(s['final_gap'] or s['gap_min']):.2e} | {float(r8['G6']):.2e} | {mt:.0f} | {float(s['wall_s']):.0f} | {f} |" if r8 else f"| {M} | {D:g} | {s['A']} | {fs:.2e} | {len(nc)} | {s['steps_tilted']} | {own} | {float(s['final_margin'] or s['margin_min']):.2e} | {float(s['final_gap'] or s['gap_min']):.2e} | - | {mt:.0f} | {float(s['wall_s']):.0f} | {f} |"))
rows.sort()
print('| M | D | A | start \\|F\\| | Newton calls | steps used | own plan | margin | min(c−x) | G6 | mean t_jac (s) | wall (s) | file |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for r in rows: print(r[2])
