"""Lagrange weights in D^-1/2 of the walk's states for a prediction at D"""
Ds = [float(x.split('/')[-1].split('_')[1]) for x in open('walk/n.txt').read().split() if x.count('_') > 1]
def w(h, d):
    r = []
    for a in h:
        p = 1
        for b in h:
            if a != b: p *= (d**-.5 - b**-.5) / (a**-.5 - b**-.5)
        r.append(p)
    return r
H = [d for d in Ds if d <= 130]
for d, hs in ((135, H), (140, H), (150, H + [140]), (134, H), (138, H + [134])):
    for n in (14, 10, 8):
        h = hs[-n:]; print(d, n, h[0], ' '.join(f'{a:.0f}@{x:g}' for a, x in zip(w(h, d), h)))
