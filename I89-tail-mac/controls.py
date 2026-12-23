"""Run from solver/factored_s. Cache the generated response in memory across checks."""
import contextlib
import io
import math
from pathlib import Path
import subprocess
import sys
import traceback

sys.path.insert(0, str(Path.cwd()))
import join2_weight as w

out = Path(__file__).resolve().parent
point = out.parent / 'I89-weight-sprite' / 'point.npz'
response = io.BytesIO()
w.run_resp(dict(pointfile=point, out=response))
old = {}
exec(subprocess.check_output(['git', 'show', '24e33b980:solver/factored_s/join2_weight.py']), old)
for kc in (620, 1000):
    response.seek(0)
    pt = w.Point(point, response, Kc=kc)
    for nu in (0.50999, math.nextafter(pt.tl, 0), pt.tl, math.nextafter(pt.tl, 1)):
        a = old['grid_row'](pt, 9, nu)
        b = w.grid_row(pt, 9, nu)
        print('Kc', kc, 't', pt.tl, 'nu', nu, 'tail', a['tail_sup'], b['tail_sup'],
              'admissible', a['admissible'], b['admissible'], flush=True)
        if nu < pt.tl:
            assert not a['admissible'] and not b['admissible'] and math.isinf(b['tail_sup'])
        else:
            assert math.isclose(a['tail_sup'], b['tail_sup'], rel_tol=1e-12)
            assert a['admissible'] == b['admissible']
for mode in ('plain', 'scale', 'weight', 'S', 'tail'):
    response.seek(0)
    opts = dict(pointfile=point, resp=response)
    if mode != 'plain':
        opts['mutate'] = mode
    path = out / ('check_' + mode + '.log')
    with path.open('w') as f, contextlib.redirect_stdout(f):
        try:
            rc = w.run_check(opts)
        except ValueError:
            traceback.print_exc(file=f)
            rc = 1
    failures = [s for s in path.read_text().splitlines() if s.startswith('FAIL ')]
    print(mode, rc, failures, flush=True)
    assert rc == int(mode != 'plain') and bool(failures) == (mode != 'plain')
    if mode == 'tail':
        assert all(line.startswith('FAIL tail ') for line in failures)
