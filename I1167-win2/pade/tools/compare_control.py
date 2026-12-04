"""compare_control.py IN.json OUT.json: a copy of a peak_plants.json with chord2's P_lo at wf 1.0, n 23 moved by 2e-9 relative, the planted
difference that compare_peak.py's criterion must reject (compare_control_planted.txt)."""
import json
import sys

a = json.load(open(sys.argv[1]))
a["nodes"]["1.0"]["twins"]["chord2"]["23"]["P_lo"] *= 1 + 2e-9
json.dump(a, open(sys.argv[2], "w"))
