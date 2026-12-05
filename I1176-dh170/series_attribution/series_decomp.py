"""#1176: where the track-C series' change comes from. Variants of the delta_all rows fed to track_c.load_real:
old = HEAD rows (control: reproduces the quoted series), new = this branch's rows, newval_oldsig = new values with the
old err on the rows whose value or err changed, oldval_newsig = old values with the new err."""
import csv, sys, os, time
sys.argv = ["track_c.py", "csv"]
sys.path.insert(0, "/home/nathan/Source/choptuik-1176kf21b/hp")
import track_c as T
import mpmath as mp
SP = os.path.dirname(os.path.abspath(__file__))
old = list(csv.DictReader(open(SP + "/delta_all_head.csv")))
new = list(csv.DictReader(open("/home/nathan/Source/choptuik-1176kf21b/hp/data/delta_all.csv")))
assert [r["D"] for r in old] == [r["D"] for r in new]
def mix(val_from, sig_from):
    out = []
    for o, n in zip(old, new):
        r = dict(val_from[len(out)])
        r["err"] = sig_from[len(out)]["err"]
        out.append(r)
    return out
def kind72(rows, kind):
    out = []
    for r in rows:
        r = dict(r)
        if round(float(r["D"]), 6) in (72.0, 72.4):
            r["kind"] = kind
        out.append(r)
    return out
variants = {"old": old, "new": new, "newval_oldsig": mix(new, old), "oldval_newsig": mix(old, new),
            "old_plus2": kind72(old, "qd"), "new_noN": kind72(new, "pinned")}
which = sys.argv_variants if hasattr(sys, "argv_variants") else None
for name in os.environ["VARIANTS"].split(","):
    t0 = time.time()
    real = T.load_real(variants[name])
    fits = T.all_fits(real)
    out = []
    for D in (250, 300, 400, "inf"):
        est = T.estimate(fits, "inf" if D == "inf" else mp.mpf(D))
        out.append((D, float(est["value"].mid()), est["E"]))
    print(name, "n=%d" % len(real), "%.0f s" % (time.time() - t0), " ".join("D%s %.13f E %.2e" % o for o in out), flush=True)
