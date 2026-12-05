"""C1 (#1223): my reader's shifts against #1146's CSV shift columns, relative <= 2e-6 at every M 48 row they hold.
    python3 -I check_reader.py MINE.csv RAW   -> exit 0 if every compared row agrees, 1 otherwise (prints each row)
"""
import csv
import os
import sys

TOL = 2e-6
SOURCES = ["I1146-mac/far_shifts.csv", "I1146-mac/live_0303c/far_shifts_D50000_0303c.csv", "I1161-mm5/far_shifts_D32000.csv"]


def main(mine_path, raw):
    mine = {}
    with open(mine_path) as fh:
        for r in csv.DictReader(fh):
            mine[(int(r["D"]), int(r["harm"]))] = float(r["shift"])
    n_ok = n_bad = 0
    seen = set()
    for src in SOURCES:
        with open(os.path.join(raw, src)) as fh:
            for r in csv.DictReader(fh):
                if int(r["M"]) != 48:
                    continue
                key = (int(r["D"]), int(r["harm"]))
                if key not in mine:
                    continue
                ref = float(r["shift"])
                rel = abs(mine[key] - ref) / abs(ref) if ref != 0 else abs(mine[key])
                ok = rel <= TOL
                seen.add(key)
                n_ok += ok
                n_bad += not ok
                print(f"{'ok ' if ok else 'BAD'} D {key[0]:>6} h{key[1]:<3} mine {mine[key]: .6e} csv {ref: .6e} rel {rel:.2e}  [{src}]")
    # a row of the CSVs may be listed in two files (D 50000 in the live file and the first): both are compared
    print(f"rows compared {n_ok + n_bad}, distinct (D, harmonic) {len(seen)}, ok {n_ok}, bad {n_bad}")
    return 0 if n_bad == 0 and n_ok > 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
