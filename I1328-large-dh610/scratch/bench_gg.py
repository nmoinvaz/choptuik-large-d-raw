"""form_s.py jump with the wall time of each Jacobian, factorization and residual: BENCH_OUT=DIR python bench_gg.py HP COMMAND ... (form_s.py's command and arguments)"""
import json, os, sys, time, resource
T0 = time.time(); hp = sys.argv[1]; sys.path.insert(0, hp)
import multidouble
import form_s
rec = []
def wrap(kind, f):
    def g(*a, **k):
        t = time.time(); r = f(*a, **k); rec.append((kind, round(t - T0, 2), round(time.time() - t, 3))); return r
    return g
mk = form_s.make_solver_s
def mk2(*a, **k):
    s = mk(*a, **k); return Proxy(s)
class Proxy:
    def __init__(p, s): p.__dict__['_in'] = s
    def __getattr__(p, n):
        if n == 's': raise AttributeError(n)
        f = getattr(p._in, n); return wrap(n, f) if n in ('jacobian_s', 'residual_s', 'newton_s') else f
    def __setattr__(p, n, v): setattr(p._in, n, v)
form_s.make_solver_s = mk2
multidouble.dd_solve = wrap('dd_solve', multidouble.dd_solve)
Q = multidouble.QDLu
class QW:
    def __init__(q, *a): t = time.time(); q.lu = Q(*a); rec.append(('QDLu', round(t - T0, 2), round(time.time() - t, 3)))
    def solve(q, *a): t = time.time(); r = q.lu.solve(*a); rec.append(('qd_solve', round(t - T0, 2), round(time.time() - t, 3))); return r
multidouble.QDLu = QW
dd0 = form_s.delta_digits if hasattr(form_s, 'delta_digits') else None
rc = 1
try: rc = getattr(form_s, 'cmd_' + sys.argv[2])(sys.argv[3:])
finally:
    k = {}
    for a, t, s in rec: k.setdefault(a, []).append(s)
    out = dict(rc=rc, wall=round(time.time() - T0, 1), cpu=round(time.process_time(), 1), peak_mb=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024), kinds={a: dict(n=len(v), mean=round(sum(v) / len(v), 3), total=round(sum(v), 1)) for a, v in k.items()}, start_utc=time.strftime('%F %T', time.gmtime(T0)), calls=rec)
    json.dump(out, open(os.path.join(os.environ['BENCH_OUT'], sys.argv[2] + '.json'), 'w')); print({a: b for a, b in out.items() if a != 'calls'})
sys.exit(rc)
