import json, sys, time
from fractions import Fraction
from flint import arb, ctx, fmpz, fmpz_poly
ctx.prec = 300
d = json.load(open(sys.argv[1])); RHO = Fraction(41, 1024)
SC = 1100   # exact doubles are multiples of 2^-1074
def to_int(x):
    f = Fraction(x) * 2**SC; assert f.denominator == 1; return int(f)
Mc, Jc = 71, 130
S = 285; L = 71
A = {}; B = {}
for j, mu, rh, ih, rl, il in d["Y"]:
    A[(j, mu)] = to_int(rh) + to_int(rl); B[(j, mu)] = to_int(ih) + to_int(il)
def poly(D, deg):
    c = [0] * (deg + 1)
    for (j, mu), v in D.items(): c[j * S + mu + L] = v
    return fmpz_poly(c)
t0 = time.time()
pa, pb = poly(A, Jc * S + 2 * L), poly(B, Jc * S + 2 * L)
re = pa * pa - pb * pb; im = 2 * pa * pb      # Y^2 scaled 2^(2 SC)
print("mult", time.time() - t0, flush=True)
def arbmod(r, i, sh):   # modulus of integers r+ i i scaled 2^-sh
    return (arb(r) ** 2 + arb(i) ** 2).sqrt() * arb(2) ** (-sh)
def sums(sigmas):
    # Y entries
    ym = [(j, abs(mu), arbmod(A[(j, mu)], B[(j, mu)], SC)) for (j, mu) in A]
    rc, ic = re.coeffs(), im.coeffs()
    em = []
    for pos in range(len(rc)):
        r, i = int(rc[pos]), int(ic[pos])
        if r or i:
            k, rem = divmod(pos, S); h = rem - 2 * L   # exponent = k*S + h1+h2 + 2L ; here pos used h+L per factor so sum h + 2L
            em.append((k, abs(h), arbmod(r, i, 2 * SC) / 2))
    out = {}
    for s in sigmas:
        sg = arb(s); y = y1 = e = e1 = arb(0)
        for j, m, v in ym:
            w = v * (sg * m).exp(); y += w; y1 += w / (j + 1)
        for k, m, v in em:
            w = v * (sg * m).exp(); e += w; e1 += w / (k + 1)
        out[s] = dict(y=y, y1=y1, e=e, e1=e1)
    return out
res = sums(sys.argv[2:])
for s, v in res.items(): print(s, {k: v[k].str(14, radius=False) for k in v})
json.dump({s: {k: float(v[k].mid()) for k in v} for s, v in res.items()}, open("/home/sprite/out361trunc2rev/scratch/norms_own.json", "w"), indent=1)
