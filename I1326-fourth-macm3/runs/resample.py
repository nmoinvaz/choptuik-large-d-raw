"""resample.py STATE.npz OUT.npz M: a form-S state on M points of the half period (form_s.resample_s), other metadata kept."""
import os
import sys

sys.path.insert(0, "/Users/nathan/Source/choptuik-1328s4/hp")
from form_s import resample_s  # noqa: E402
from octo_corrector import load_o, save_o  # noqa: E402

state, out, M1 = sys.argv[1], sys.argv[2], int(sys.argv[3])
z8, meta = load_o(state)
M = int(meta["M"])
if M1 != M:
    z8 = resample_s(z8, M, M1, len(meta["nodes"]))
save_o(out, z8, dict(meta, M=M1, source=f"resample.py {os.path.basename(state)} from M {M}"))
print(f"{out}: M {M} -> {M1}, Delta {float(z8[0][-1]):.16f}")
