"""order.py LIST D: error of d4(0)'s harmonics predicted at the state n_D from the last n states before it, by n"""
import sys, re
src=open('scratch/d4cmp.py').read().split('\n'); exec('\n'.join(src[1:src.index(next(l for l in src if l.startswith('    return')))+1]))
D=lambda p: float(re.search(r"([\d.]+)(_qd)?.rts$",p.replace("g10","10")).group(1).strip("."))
L=[l.strip() for l in open(sys.argv[1])]; d=float(sys.argv[2])
tgt=next(p for p in L+sys.argv[3:] if D(p)==d); H=[p for p in L if D(p)<d]
a={p:rd(p) for p in H[-14:]}; b=rd(tgt)
f=lambda x: 1/mp.sqrt(mp.mpf(x))
for n in range(2,15):
    h=H[-n:]; w=[mp.fprod((f(d)-f(D(q)))/(f(D(p))-f(D(q))) for q in h if q!=p) for p in h]
    e=[mp.fsum(wi*a[p][k]*mp.sqrt(mp.mpf(D(p))/d) for p,wi in zip(h,w))-b[k] for k in range(16)]
    print('%2d %7.0f '%(n,sum(abs(x) for x in w)),' '.join('%.0e'%abs(v) for v in e))
