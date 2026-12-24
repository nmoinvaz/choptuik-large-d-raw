"""certify_M2.py box with the 384-bit start data and a line of max|q| and the four radii at each checkpoint.
Nothing in the certificate code changes: the two module values are patched in memory.
GROWTH_CAUCHY=c sets the radius of the Cauchy box the derivatives of eta are bounded on (certify_M2.CAUCHY, 1e-3).
usage: growth.py HISTORY CKPT_SEC certify_M2.py box 9 ..."""
import os
import runpy
import sys

sys.path.insert(0, ".")
import certify_M2_lohner as L2
import certify_M_lohner as CL
import fixed_point_M as FPM

hist, CL.CKPT_SEC = sys.argv[1], float(sys.argv[2])
d = list(FPM.run_M.__defaults__)
assert d[3] == 320, d
d[3] = 384
FPM.run_M.__defaults__ = tuple(d)

save = L2.save_ckpt2


def save_and_record(path_file, key, lo, k, t, h, steps_done, steps_leg):
    save(path_file, key, lo, k, t, h, steps_done, steps_leg)
    q = max(float(abs(x).upper()) for x in lo.q)
    rs, rv, rw, rvx = lo.radii()
    with open(hist, "a") as fh:
        fh.write(f"leg {k} t {float(t):.6f} steps {getattr(lo, 'total_steps', 0)} centre_q {q:.3e} state {rs:.3e} "
                 f"V0 {rv:.3e} W {rw:.3e} VX {rvx:.3e}\n")


L2.save_ckpt2 = save_and_record
sys.argv = sys.argv[3:]
if os.environ.get("GROWTH_CAUCHY"):
    import certify_M2 as C2M
    C2M.CAUCHY = os.environ["GROWTH_CAUCHY"]
    print(f"Cauchy box radius {C2M.CAUCHY}", flush=True)
    C2M.main()
else:
    runpy.run_path(sys.argv[0], run_name="__main__")
