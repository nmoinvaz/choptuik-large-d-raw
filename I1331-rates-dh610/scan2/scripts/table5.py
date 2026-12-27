"""D 20.043653, solution 2: the five zeros (real, pair b, pair c with conjugates) at M 48 and 64, from rt_modes.csv."""
import csv
R = "/home/nathan/Source/choptuik-1331rates/solver/rt/data/rt_modes.csv"
rows = [r for r in csv.DictReader(open(R)) if r["solution"] == "2" and abs(float(r["D"]) - 20.043653) < 1e-6]
def at(M, name):
    for r in rows:
        if int(r["M"]) != M:
            continue
        z = complex(float(r["lambda"]), float(r["lambda_im"] or 0))
        k = "real" if z.imag == 0 else ("b" if abs(z.real - 2.07) < 0.05 else "c")
        if k == name:
            return z, float(r["constraint"])
print("zero    M 48 lambda              M 64 lambda              step (64-48) |step|   constraint 48  64    ratio to real 48  64")
for k in ("real", "b", "c"):
    (z48, c48), (z64, c64) = at(48, k), at(64, k)
    r48, r64 = c48 / at(48, "real")[1], c64 / at(64, "real")[1]
    s = z64 - z48
    print(f"{k:5} {z48.real:.6f}{z48.imag:+.6f}i  {z64.real:.6f}{z64.imag:+.6f}i  {s.real:+.2e}{s.imag:+.2e}i  {abs(s):.1e}   {c48:.1e} {c64:.1e}   {r48:.2f} {r64:.2f}")
for k in ("real", "b", "c"):
    (z32, c32) = at(32, k)
    print(k, "M 32 constraint", f"{c32:.1e}", "M 32->48->64:", f"{c32:.1e} {at(48,k)[1]:.1e} {at(64,k)[1]:.1e}")
