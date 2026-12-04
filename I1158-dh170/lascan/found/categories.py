"""the sites check_la_sites.py found (#1158), by group. Run from solver/proof; writes sites_by_file.tsv beside this script and prints
the counts. The group of a site is read from the reason of the exemption that covers it."""
import collections, os, sys
sys.path.insert(0, os.getcwd())
import check_la_sites as c

HERE = os.path.dirname(os.path.abspath(__file__))
claim = {os.path.relpath(p, c.HERE) for p in c.claim()}
INSTR = {"flint_probe.py", "detla_audit.py", "prec_trace.py", "gslow_svd.py"}

def group(name, reason):
    if name in claim:
        return "A  in the claim of #1159 (the 29 files of the closure of ENTRIES)"
    if reason in (c.MPIV, c.WEIGHT, c.REVIEW) or name.startswith("review"):
        return "D  review scripts (mpmath.iv, float64 weights certified exactly, independent implementations)"
    if reason.startswith("libm ") or reason.startswith("a float64 fit or sample"):
        return "C  float64 or libm value that feeds a stored output (libm constants, rounded-outward rule fits)"
    if "(printed)" in reason or name == "entire_cert_omega_probe.py":
        return "E  double-precision checks, prints, plots and harnesses (no stored certificate output)"
    if ("a transcendental of a ball" in reason or reason == c.SQ or reason.startswith(("mpmath mpf", "python-flint's version", "arb ** an integer"))):
        return "B  ball transcendental, power or version string in a script that writes a stored certificate output"
    if name in INSTR:
        return "F  instruments: probes, audits, tracers, diagnostics"
    return "E  double-precision checks, prints, plots and harnesses (no stored certificate output)"

rows, per, files_per = [], collections.Counter(), collections.defaultdict(set)
for name, line, func, kind, snip in c.scan(c.discover()):
    key = next((k for k in ((name, func, kind), (name, func), (name, None)) if k in c.EXEMPT), None)
    g = group(name, c.EXEMPT.get(key, "") if key else "")
    rows.append((name, func, kind, line, snip.replace("\t", " "), g))
    per[g] += 1
    files_per[g].add(name)
open(os.path.join(HERE, "sites_by_file.tsv"), "w").write("file\tfunction\tkind\tline\tsnippet\tgroup\n" + "\n".join("\t".join(map(str, r)) for r in rows) + "\n")
print(f"{len(rows)} sites in {len({r[0] for r in rows})} files")
for g in sorted(per):
    print(f"{per[g]:5d} sites {len(files_per[g]):4d} files  {g}")
