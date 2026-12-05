"""#1176 desk: what the dd rows' err can gain in track C. Variants of main's delta_all rows fed to track_c.load_real:
main = control (reproduces the quoted series); dd_floor = every dd row of D 8.25-73 at err 1e-16 (the fit's floor,
the most a quad-double polish can gain here); dd_x10 = dd err x10 (sensitivity control: the fit must move)."""
import csv, sys, os, time
sys.argv = ["track_c.py", "csv"]
sys.path.insert(0, "/home/nathan/Source/choptuik-1176kf21b/hp")
import track_c as T
import mpmath as mp
SP = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(SP + "/delta_all.csv")))
def dd(f):
    out = []
    for r in rows:
        r = dict(r)
        if r["kind"] == "dd" and 8.25 <= float(r["D"]) <= 73.0:
            r["err"] = repr(f(float(r["err"])))
        out.append(r)
    return out
variants = {"main": rows, "dd_floor": dd(lambda e: 1e-16), "dd_x10": dd(lambda e: 10 * e)}
for name in os.environ["VARIANTS"].split(","):
    t0 = time.time()
    real = T.load_real(variants[name])
    fits = T.all_fits(real)
    out = []
    for D in (250, 300, 400, "inf"):
        est = T.estimate(fits, "inf" if D == "inf" else mp.mpf(D))
        out.append((D, float(est["value"].mid()), est["E"]))
    print(name, "n=%d" % len(real), "%.0f s" % (time.time() - t0), " ".join("D%s %.13f E %.2e" % o for o in out), flush=True)
