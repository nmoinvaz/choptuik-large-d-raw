"""The tilt of box_start.py's chart (kit/box_1e-28/chart.json) against the tilt in the stored box file and in each stored M = 7 chart file."""
import json, subprocess, sys, os
from fractions import Fraction as Q
O = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.expanduser("~/Source/choptuik-sa-i360/solver/proof/capd_flow"))
import flow_io as F
RAW = os.path.expanduser("~/Source/choptuik-large-d-raw"); D = os.path.expanduser("~/Source/choptuik-sa-i360/solver/proof/data")
ch = json.load(open(f"{O}/kit/box_1e-28/chart.json")); T = [r[:2] for r in ch["T"][2:]]
box = json.load(open(f"{O}/raw_in/A_M2_box_M7_fallback.json")); print("the stored box file names its chart:", box["chart"])
def show(name, d):
    C = [[F.S.mid(F.S.arb_str(v)) for v in r] for r in d["C"]]
    print(f"{name}: largest difference of a tilt {float(max(abs(Q(a) - b) for r, s in zip(T, C) for a, b in zip(r, s))):.2e}, same centre {d.get('p') == ch['p']}")
show("box file", box)
files = [f"{D}/{f}" for f in sorted(os.listdir(D)) if "chart_M7" in f]
for f in files: show(f"data/{os.path.basename(f)}", json.load(open(f)))
for f in subprocess.run(["git", "-C", RAW, "ls-tree", "-r", "--name-only", "origin/main"], capture_output=True, text=True).stdout.split():
    if "A_M2_chart_M7" in f: show(f"raw {f}", json.loads(subprocess.run(["git", "-C", RAW, "show", f"origin/main:{f}"], capture_output=True, text=True).stdout))
