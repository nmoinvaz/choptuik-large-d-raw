import sys, json
sys.path.insert(0,'/home/sprite/w360j/solver/proof/capd_flow')
import jump_second as J
from flint import arb, acb, fmpq, ctx
ctx.prec=320
box=json.load(open('/home/sprite/raw360j/I360-win2/m7_cert015/lemma6a/A_M2_6a_M7_cert015.json'))
st=json.load(open('/home/sprite/out360j/stage2/stored_M7.json'))
Z=arb(fmpq(1,256)); wsS=[arb(fmpq(*float.fromhex(t).as_integer_ratio())) for t in st['wts_S']]
lo,hi=J.parse_ball(st['rho'])
for hb in (arb(0), arb(fmpq(1,10**6))):
  x=[acb(J.ball(v))+acb(arb(0,hb)) for v in box['p']]
  for name,rho in (('rho_S', arb(fmpq(hi.numerator,hi.denominator))), ('rho=0', arb(0))):
    fe=J.FlatEstimate(7,x,20,Z,rho,wsS,91); fe.series(); fe.lipschitz(); fe.perron()
    print('box', 'point' if hb==0 else '1e-6', name, J.decimal_up(fe.lam(),14))
