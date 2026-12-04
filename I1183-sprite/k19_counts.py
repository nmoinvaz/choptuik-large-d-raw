# k19_counts.py: text-number counts per key of planted_checks_k19.json (committed, default-mode rerun, --nodes rerun) and the jsonl records
import json, re
NUM = re.compile(r'[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?')
def count(x): return len(NUM.findall(json.dumps(x, indent=1)))
fs = {"committed": "/home/sprite/w1183/solver/inner_amp/planted_checks_k19.json", "default mode": "treeS/solver/inner_amp/planted_checks_k19.json",
      "--nodes": "treeK19N/solver/inner_amp/planted_checks_k19.json"}
d = {k: json.load(open(f)) for k, f in fs.items()}
print(f"{'key':45s}" + "".join(f"{k:>14s}" for k in fs))
for key in sorted(set().union(*d.values())):
    print(f"{key:45s}" + "".join(f"{count(v[key]) if key in v else '-':>14}" for v in d.values()))
print(f"{'sum over values':45s}" + "".join(f"{sum(count(x) for x in v.values()):>14}" for v in d.values()))
print(f"{'digit groups in the key names':45s}" + "".join(f"{sum(len(NUM.findall(k)) for k in v):>14}" for v in d.values()))
print(f"{'whole file (win2 rule)':45s}" + "".join(f"{len(NUM.findall(open(f).read())):>14}" for f in fs.values()))
def recs(fn):
    return [(json.loads(l)["name"], len(NUM.findall(l))) for l in open(fn) if l.strip()]
c = recs("/home/sprite/w1183/solver/inner_amp/planted_results_k19.jsonl"); r = recs("treeS/solver/inner_amp/planted_results_k19.jsonl"); n = recs("treeK19N/solver/inner_amp/planted_results_k19.jsonl")
print(f"\njsonl records/numbers: committed {len(c)}/{sum(x for _, x in c)}, default mode {len(r)}/{sum(x for _, x in r)}, --nodes {len(n)}/{sum(x for _, x in n)}")
print("records added by the default mode:", [(a, b) for a, b in r if a not in {x for x, _ in c}])
print("committed records an exact prefix of the default-mode file:", [l for l in open('/home/sprite/w1183/solver/inner_amp/planted_results_k19.jsonl')] == [l for l in open('treeS/solver/inner_amp/planted_results_k19.jsonl')][:len(c)])
