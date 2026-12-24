import json, math, re, sys
import numpy as np
RHO = 41/1024
nf = json.load(open('/home/sprite/out361trunc2rev/scratch/norms_own.json'))
om = 3.82213590495805008538969537484
# log, raised by one unit of last digit
t = open('/home/sprite/in361/inf130.log').read()
def up(s):
    m = re.fullmatch(r'([0-9.]+)(?:e([+-][0-9]+))?', s); mant, ex = m.group(1), int(m.group(2) or 0)
    d = len(mant.split('.')[1]) if '.' in mant else 0
    return (float(mant) + 10.0**-d) * 10.0**ex
g = lambda p: up(re.search(p, t).group(1))
R = g(r'; R ([0-9.e+-]+)'); XA = g(r"\|X'A\| ([0-9.e+-]+)"); ZA = g(r'next to it ([0-9.]+) at'); Zhi = g(r'j > \d+: ([0-9.]+)'); Zom = g(r'w: ([0-9.e+-]+)')
print('log (raised):', R, XA, ZA, Zhi, Zom)
Mb = 31; wl = om*0.999999
# center norms at sigma 0 (own float64): Y, E, c, Z
d = json.load(open('/home/sprite/in361/inf130.json')); Jc, Mc = 130, 71
Y = np.zeros((Jc+1, 2*Mc+1), complex)
for j, mu, a, b, c_, e_ in d['Y']: Y[j, mu+Mc] = complex(a+c_, b+e_)
NC = 70; N = 200; H = 4*Mc+16; ctr = H
def pad(a): 
    o = np.zeros((a.shape[0], 2*H+1), complex); k = (a.shape[1]-1)//2; o[:, H-k:H+k+1] = a; return o
Yp = pad(Y)
def hc(a, b): return np.convolve(a, b)[H:3*H+1]
E = np.zeros((N+1, 2*H+1), complex)
for k in range(NC+1):
    for l in range(max(0, k-Jc), min(k, Jc)+1): E[k] += hc(Yp[l], Yp[k-l])/2
c = np.zeros((NC+1, 2*H+1), complex); c[0, H] = 1
for m in range(1, NC+1):
    acc = np.zeros(2*H+1, complex)
    for l in range(m): acc += hc(c[l], E[m-1-l])
    c[m] = RHO*acc/(2*m)
Yq = np.zeros((N+1, 2*H+1), complex); Yq[:Jc+1] = Yp
W = np.zeros((N+1, 2*H+1), complex)
for k in range(N+1):
    for l in range(min(k, NC)+1): W[k] += hc(c[l], Yq[k-l])
mu = np.arange(-H, H+1); Z = np.zeros_like(W)
for j in range(N): Z[j] = 2*(j+1)/(RHO*(2*j+2+1j*mu*om))*W[j+1]
n0 = dict(Y=np.abs(Yp).sum(), E=np.abs(E).sum(), c=np.abs(c).sum(), Z=np.abs(Z[:N]).sum())
print('own n0', n0, 'tail c', np.abs(c[-3:]).sum())
nj = json.load(open('/home/sprite/w361trunc2rev/solver/inner_conv/data/trunc_norms.json'))['norm0']; print('file n0', {k: nj[k] for k in n0})
json.dump({k: float(v) for k, v in n0.items()}, open('/home/sprite/out361trunc2rev/scratch/n0_own.json', 'w'))
