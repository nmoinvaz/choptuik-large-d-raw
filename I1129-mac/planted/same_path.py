"""#1129 check that a rerun follows a run's path (raw README, "The chord floor rule, revised"): Delta - Delta0 and
max|(I-UU^T)F_p| at iterates 0..N-1 of NEW equal OLD's exactly. Control: NEW's iterate i against OLD's i+1 must differ.
Usage (from this folder): same_path.py OLD.jsonl NEW.jsonl N. Exit 0 iff the check passes and the control fires."""
import json
import sys


def main(a):
    old = {r["it"]: r for r in map(json.loads, open(a[0]))}
    new = {r["it"]: r for r in map(json.loads, open(a[1]))}
    its = range(int(a[2]))
    miss = [i for i in its if i not in old or i not in new]
    ok = not miss and all(old[i]["dDelta"] == new[i]["dDelta"] and old[i]["maxF_P"] == new[i]["maxF_P"] for i in its)
    fired = not miss and all(old[i + 1]["maxF_P"] != new[i]["maxF_P"] for i in its if i + 1 in old)
    for i in its:
        if i in old and i in new:
            print(f"it {i}: Delta - Delta0 {old[i]['dDelta']:+.16e} / {new[i]['dDelta']:+.16e}; max|(I-UU^T)F_p| "
                  f"{old[i]['maxF_P']:.16e} / {new[i]['maxF_P']:.16e}")
    print(f"missing iterates {miss}; check {'PASS' if ok else 'FAIL'}; control (shifted by one) "
          f"{'fired' if fired else 'DID NOT FIRE'}; rc {0 if ok and fired else 1}")
    return 0 if ok and fired else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
