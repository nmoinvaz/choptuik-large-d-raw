#!/usr/bin/env python3
"""R3: start residual |F|0 = K3 * prod|D - D_i|.  python -I k3_fit.py"""
import numpy as np, csv
# measured K3 (written-before-run predictions are in raw p5q_predictions.csv): M 320 chain, M 384 chain
k3_320 = [(3.040, 5.7e5, 'retro'), (3.035, 7.54e5, 'run'), (3.0325, 9.58e5, 'run'), (3.031, 1.221e6, 'run'), (3.030, 1.776e6, 'run 2nd attempt')]
k3_384 = [(3.038, 5.93e5, 'run'), (3.036, 6.87e5, 'run'), (3.033, 8.47e5, 'run')]
rows = []
def onestep(ch, tag):
    for i in range(2, len(ch)):
        (D0, K0, _), (D1, K1, _), (D2, K2, _) = ch[i-2], ch[i-1], ch[i]
        sl = np.log(K1/K0)/(D1-D0)
        pred = K1*np.exp(sl*(D2-D1))
        ctl = ch[0][1] if tag == 'M320' else ch[0][1]           # constant K3 = first value of the chain
        rows.append(dict(chain=tag, D=D2, K3_obs=K2, K3_pred=pred, ratio=pred/K2, control_const_ratio=ctl/K2))
onestep(k3_320, 'M320'); onestep(k3_384, 'M384')
for r in rows: print(r)
with open('/home/sprite/out1216/r3_k3.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
# local log-slope of K3 in D
for ch in (k3_320, k3_384):
    print([ (round((a[0]+b[0])/2, 5), round(np.log(b[1]/a[1])/(b[0]-a[0]),1)) for a, b in zip(ch[:-1], ch[1:])])
