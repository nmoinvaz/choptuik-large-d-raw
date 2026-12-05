"""Assemble REPORT.md = header (pass rules) + body + sweep section + tail. Sweep table is generated from sweep_largeD_conv.tsv."""
import csv, os
H = os.path.expanduser("~/out1215/")
head = open(H + "REPORT_head.md").read(); body = open(H + "REPORT_body.md").read(); tail = open(H + "REPORT_tail.md").read()
rows = list(csv.reader(open(H + "sweep_largeD_conv.tsv"), delimiter="\t"))[1:]
ent = {"1810.02314": "Q1-4", "2003.11394": "Q1-2", "1802.08191": "Q1-3", "2601.14358": "Q1-7", "1611.09310": "Q1-5", "2009.11823": "Q1-11", "1707.08973": "Q1-12", "1711.00287": "Q1-13"}
cls = {"1904.12862": "hydrodynamic dispersion series, radius of convergence set by mode collisions in complex q² (not 1/D)",
       "2109.15081": "heavy-ion hydrodynamic attractors review (gradient series; not 1/D)",
       "2207.00013": "Bjorken-flow correlators (gradient series; not 1/D)", "1908.09957": "kinetic-theory attractor (gradient series; not 1/D)",
       "2001.07220": "late-time transseries in e^{-iωt} for entropy currents (not 1/D)", "1712.09400": "large-D membrane; matches are references to resurgence papers",
       "2202.08826": "'resurgence of interest'; a remark on the hydrodynamic radius of convergence (not 1/D)", "1806.04637": "large-D membrane; radius of convergence of a series in x², not 1/D",
       "2308.01371": "hydrodynamic dispersion has finite radius of convergence (not 1/D)", "1511.08706": "a wavefunction 'not convergent' at large R; not the 1/D series"}
n = len(rows); err = [r for r in rows if r[2].startswith("ERROR")]; hit = [r for r in rows if not r[2].startswith("0 ") and not r[2].startswith("ERROR")]
s = ["\n## Sweep: full-text search of 75 papers citing the convergence works\n",
     "Input: all records with an arXiv number in `cites_Bjorken1810`, `cites_QNM1502`, `cites_EH2003`, `cites_ELMST1802`, `cites_SuzukiTanabe1506` whose title matches `large|1/D|1/n|dimension|membrane|brane|string|Gregory|decoupl|inverse|Bjorken|quasinormal|hydrodynamic`, first 75 in harvest order. Pattern: `Borel|asymptotic (series|but not convergent|nature|character)|not convergent|does not converge|do not converge|divergent (series|expansion)|radius of convergence|factorial growth|non-?convergen|trans-?series|resurgen|Gevrey`. Command: see Reproduction. Output: `sweep_largeD_conv.tsv`, texts under `src/sweep_*/`.\n",
     f"Result: {n} papers; {n-len(err)} downloaded and searched; {len(err)} failed ({', '.join(r[0]+' ('+r[2][6:]+')' for r in err)}); {len(hit)} with at least one match; {n-len(err)-len(hit)} with none.\n",
     "| arXiv | Title | Matches | Where it is treated |", "|---|---|---|---|"]
for r in sorted(hit, key=lambda r: -int(r[2].split()[0])):
    s.append(f"| {r[0]} | {r[1][:70]} | {r[2].split()[0]} | {ent.get(r[0]) and 'row '+ent[r[0]] or cls.get(r[0], '')} |")
s.append("\nThe pattern also matches \"resurgence\" in other senses and hydrodynamic-gradient trans-series, which is why most hits are not about 1/D. The three new rows (Q1-11 to Q1-13) are weak: none gives a growth rate or a radius for a 1/D series. **The sweep is a bound on what these 75 texts say, not on the literature.**\n")
open(H + "REPORT.md", "w").write(head + body + "\n".join(s) + tail)
print("written", len(head + body + tail))
