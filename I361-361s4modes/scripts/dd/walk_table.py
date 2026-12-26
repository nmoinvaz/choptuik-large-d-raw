"""walk_table.py SUMMARY...: per walk, the block, pieces, count, the largest step, the two scalings' distance, whether both criteria hold, and the time"""
import json, sys

print("| walk | block | pieces | winding | largest step (rad) | scalings differ by at most | counts | s |\n|---|---|---|---|---|---|---|---|")
for p in sys.argv[1:]:
    d = json.load(open(p)); step = max(s["largest_step"] for s in d["segments"].values())
    hi = "norm" if d["right"] > 100 else f"{d['right']:g}"
    print(f"| {p.split('/')[-2].replace('dd_', '')} {d['line']:g} to {hi} | ({d['J']}, {d['M']}) | {d.get('pieces', 48)} | {d['winding']:.6f} | {step:.3f} | {d['scalings_differ']:.1e} | "
          f"{'yes' if d['is_count'] and step < 0.7 else 'no'} | {d['seconds']:.0f} |")
