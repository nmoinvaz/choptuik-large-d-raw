#!/usr/bin/env python3
"""bisect_table.py [RESDIR]: rule sets C7..C19 (x86-64, x86-64-v3 and aarch64 asm on rustc 1.94.0), each described against C7, the
widest set tried (C19's files plus dw.rs and series.rs, closures and 8 named functions kept)."""
import json, os, sys
D = sys.argv[1] if len(sys.argv) > 1 else "res"
c7 = json.load(open("rules/C7.json"))
def hot(r):
    return sum(v["lane"] for k, v in r["probes"].items() if not k.endswith("_native") and not k[6:].startswith(("mullow_", "relaxed_")))
print("| set | forced inline kept, against C7 | x86-64: crate lane calls (in hot probes), arithmetic calls, instructions | x86-64-v3: same | aarch64: arithmetic calls, instructions |")
print("|---|---|---|---|---|")
for n in ["C7", "C10", "C12", "C17", "C18", "C19", "C8", "C9", "C11", "C13", "C14", "C15", "C16"]:
    if not os.path.exists(f"{D}/{n}_x64.json"):
        continue
    r = json.load(open(f"rules/{n}.json"))
    d = [f for f in c7["keep_files"] if f not in r["keep_files"]]
    s = ["C7 itself"] if n == "C7" else []
    if d: s.append("no " + ", ".join(f"`{f}`" for f in d))
    if c7["keep_closures"] and not r["keep_closures"]: s.append("closures relaxed")
    if c7["keep_names"] and not r["keep_names"]: s.append("8 named functions relaxed")
    cells = []
    for t in ("x64", "v3"):
        j = json.load(open(f"{D}/{n}_{t}.json")); L = j["lib"]
        cells.append(f"{L['lane']} ({hot(j)}), {L['arith']}, {L['insts']:,}")
    j = json.load(open(f"{D}/{n}_arm.json"))["lib"]
    print(f"| {n}{' (final)' if n == 'C19' else ''} | {'; '.join(s)} | {cells[0]} | {cells[1]} | {j['arith']}, {j['insts']:,} |")
