"""spectrum_table.jsonl: one spectrum line per D of prev.csv, the cited state's (spectrum_cited.jsonl) where
make_sources_all.py found one, else the state prev.csv read. lowD_endgame.py table keeps the highest M at each D, so it
is given only these lines.

    python3 select_spectra.py prev.csv spectrum_cited.jsonl OTHER.jsonl [...] > spectrum_table.jsonl
"""
import csv, json, os, sys
old = list(csv.DictReader(open(sys.argv[1])))
cited = {}
for line in open(sys.argv[2]):
    r = json.loads(line)
    cited[r["D"]] = r
lines = [json.loads(x) for p in sys.argv[3:] for x in open(p)]
oldnames = {r["source"].split()[1].split("/")[-1] for r in old}
out = list(cited.values())
out += [r for r in lines if r["D"] not in cited and os.path.basename(r["file"]) in oldnames]
if len({r["D"] for r in out}) != len(out) or len(out) != len(old):
    sys.exit(f"{len(out)} lines for {len(old)} rows")
for r in sorted(out, key=lambda r: r["D"]):
    print(json.dumps(r))
