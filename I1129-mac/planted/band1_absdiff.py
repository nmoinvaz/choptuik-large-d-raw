"""#1129 measurement 2: per order j, log10 max_theta |b| of a reference band-1 run and log10 max_theta |db| of another
run's difference from it (field-wise max over U, V, Q, X, c, G), to tell a growing error mode from a growing solution.
Usage: band1_absdiff.py RUN REF [--js=0,10,...]"""
import sys
sys.path.insert(0, ".")
from band1_rec import load_run, dec, lg, OUTF, opt
from flint import ctx

run, ref = [x for x in sys.argv[1:] if not x.startswith("--")]
m1, b1, _, _ = load_run(run)
m0, b0, _, _ = load_run(ref)
js = [int(x) for x in opt("js", "0,10,20,50,100,150,200,250,300,350,400,420,430,440,450,470,490,497,498").split(",")]
print(f"{run} against {ref}: B {m1['prec']}, A0bits {m1['A0bits']}, Fbits {m1['Fbits']}, seed {m1['seed']}, "
      f"arith {m1.get('arith')}")
print("j: log10 max|b_ref| / log10 max|b_run - b_ref| (over fields and theta)")
with ctx.workprec(4000):
    for j in js:
        nb, nd = -1e9, -1e9
        for f in OUTF:
            if j >= len(b0[f]):
                continue
            xa = [dec(s) for s in b1[f][j]]
            xb = [dec(s) for s in b0[f][j]]
            nb = max(nb, max(lg(y) for y in xb))
            nd = max(nd, max(lg(p - q) for p, q in zip(xa, xb)))
        print(f"  {j}: {nb:.1f} / {nd:.1f}  (rel {nd - nb:.1f})")
