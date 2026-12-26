"""settle16.py SOLVER A.npz [...]: in double-double, the move of harmonics 0..10 on the line xi = 0.5 from 8 to 16 points per angle."""
import sys
import time
sys.path.insert(0, sys.argv[1] + "/rt")
import rt_shoot_map as R

for path in sys.argv[2:]:
    t0 = time.time()
    g = R.Map(path, bits=106, dd=True)
    move = g.settled(8)
    print(f"{path}: M {g.M} D {g.D!r}: move {move:.1e} from K = 8 to 16; inversion {g.inv:.1e}; {time.time() - t0:.0f} s; "
          f"{'ok' if move < 1e-8 else 'FAIL'}", flush=True)
