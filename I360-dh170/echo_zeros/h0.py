import sys, json
sys.path.insert(0, '/home/nathan/Source/choptuik-360z/solver/proof')
import certify_M as C
from flint import arb, ctx
FPM = C.fpm_module()
tag, r0, hb = sys.argv[1], sys.argv[2], sys.argv[3]
p = json.load(open(f'/home/nathan/Source/choptuik-360z/solver/proof/data/A_M_refine_M3_{tag}.json'))['p_out']
ctx.prec = 320
FPM.start_data_M([arb(v, hb) for v in p], 3, r0, C.ARG[3], +1, "1e-3", diag=True, verbose=True)
