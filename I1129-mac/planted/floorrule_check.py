"""#1129 check of freeze.py's floor rule change (raw README, "The chord floor rule, revised", written before any run
under it). freeze.floor_stop(cuts, k) is applied to the cuts recorded in a run's jsonl, iterate by iterate.
Check: with k = 1 it stops at the iterate the run stopped at by the floor. Control: with k = 2 it must not stop there.
Usage (from this folder): floorrule_check.py [freeze/chord_h1e-17_n24.jsonl]. Exit 0 iff the check passes and the
control fires."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freeze as fz  # noqa: E402


def first_stop(recs, k):
    cuts = []
    for r in recs[1:]:
        cuts.append(r["cut"])
        if fz.floor_stop(cuts, k):
            return r["it"]
    return None


def main(path):
    recs = [json.loads(ln) for ln in open(path)]
    rec = [r["it"] for r in recs if str(r.get("stop", "")).startswith("floor")]
    print(f"{path}: cuts {[r['cut'] for r in recs[1:]]}; recorded floor stop at it {rec}")
    s1, s2 = first_stop(recs, 1), first_stop(recs, 2)
    ok = len(rec) == 1 and s1 == rec[0]
    fired = len(rec) == 1 and s2 != rec[0]
    print(f"check: k 1 stops at it {s1}: {'PASS' if ok else 'FAIL'}; control: k 2 stops at it {s2}: "
          f"{'fired' if fired else 'DID NOT FIRE'}; rc {0 if ok and fired else 1}")
    return 0 if ok and fired else 1


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    sys.exit(main(a[0] if a else os.path.join("freeze", "chord_h1e-17_n24.jsonl")))
