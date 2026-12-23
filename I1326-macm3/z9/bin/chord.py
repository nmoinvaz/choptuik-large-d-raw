import json, sys
import mpmath as mp
mp.mp.dps = 80
m = lambda s: mp.mpf(s.strip('[]').split('+/-')[0])
d = json.load(open('in/zero7_r010.json'))
def S_of(h, M=7):
    Dg = mp.matrix([[m(x) for x in r] for r in h['Dg']])
    n = Dg.rows
    H = range(2, n)
    DHH = mp.matrix([[Dg[i, j] for j in H] for i in H])
    DHo = mp.matrix([[Dg[i, j] for j in (0, 1)] for i in H])
    DoH = mp.matrix([[Dg[i, j] for j in H] for i in (0, 1)])
    X = mp.inverse(DHH) * DHo
    return mp.matrix([[Dg[i, j] for j in (0, 1)] for i in (0, 1)]) - DoH * X
for it in (6, 10, 11):
    S = S_of(d['history'][it])
    print('S from it', it, ' '.join(mp.nstr(S[i, j], 6) for i in (0, 1) for j in (0, 1)))
S = S_of(d['history'][10])
t = json.load(open('tune7_at5_r10.json'))
r = mp.matrix([m(t['r1'][0]), m(t['r1'][1])])
st = -mp.inverse(S) * r
z = d['history'][-1]['p_out']
print('chord step from M5 zero', mp.nstr(st[0], 6), mp.nstr(st[1], 6), ' true', mp.nstr(m(z[0]) - mp.mpf(t['A']), 6), mp.nstr(m(z[1]) - mp.mpf(t['w']), 6))
h = d['history'][6]
g = mp.matrix([m(x) for x in h['g']])
Dg = mp.matrix([[m(x) for x in row] for row in h['Dg']])
H = range(2, Dg.rows)
sH = -mp.inverse(mp.matrix([[Dg[i, j] for j in H] for i in H])) * mp.matrix([g[i] for i in H])
r6 = mp.matrix([g[i] + sum(Dg[i, j] * sH[j - 2] for j in H) for i in (0, 1)])
st = -mp.inverse(S) * r6
print('chord step from it6', mp.nstr(st[0], 6), mp.nstr(st[1], 6), ' true', mp.nstr(m(z[0]) - m(h['p_in'][0]), 6), mp.nstr(m(z[1]) - m(h['p_in'][1]), 6))

j = json.load(open('jac7_z7.json'))
S = mp.matrix([[m(x) for x in r] for r in j['S']])
st = -mp.inverse(S) * r
print('accurate S7, step from M5 zero', mp.nstr(st[0], 6), mp.nstr(st[1], 6))
st = -mp.inverse(S) * r6
print('accurate S7, step from it6   ', mp.nstr(st[0], 6), mp.nstr(st[1], 6))
