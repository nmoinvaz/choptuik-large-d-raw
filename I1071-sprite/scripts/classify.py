#!/usr/bin/env python3
"""Per-file and per-branch content classes from collect2.py's JSON.

usage: classify.py ANALYSIS.json [--files] [--json OUT]

Per file (what the branch's '+' commits touched, branch tip vs main tip):
  IN       same blob as main, or >= HI of the branch's new 7-word shingles are in main
           (same file, its rename target, or any text file of main): content in main, maybe edited
  PART     LO <= coverage < HI
  MISSING  coverage < LO: main lacks the content
  NOADD    the tip adds nothing over the merge base (a deletion, a revert, or short lines only)
  GONE     the file is absent at the branch tip (deleted on the branch)
  BIN      a binary file that differs from main's (decided by hand)
Files with fewer than 5 new shingles use the line test (every added line found in main = IN).
Branch suggestion: IN if no file is PART or MISSING; MISSING if the PART/MISSING files hold
>= 50% of the branch's new shingles and at least half of them are MISSING; else PART.
The suggestion is a starting point: STALE and SCRATCH are decided by hand (overrides.json).
"""
import sys, json, argparse

HI, LO = 0.90, 0.35


def file_class(v):
    k = v["kind"]
    if k == "identical":
        return "IN", 1.0
    if k == "absent_at_tip":
        return "GONE", None
    if k == "no_added_lines":
        return "NOADD", None
    if k == "binary_differs":
        return "BIN", None
    n = v.get("n_sh", 0)
    if n >= 5:
        cov = v["n_sh_either"] / n
    else:
        na = v["n_added"]
        cov = 1.0 - v["n_missing"] / na if na else 1.0
        if v["n_missing"] == 0:
            cov = 1.0
    if cov >= HI:
        return "IN", cov
    if cov < LO:
        return "MISSING", cov
    return "PART", cov


def branch_class(files):
    cls = {p: file_class(v) for p, v in files.items()}
    tot = sum(files[p].get("n_sh", 0) for p in files)
    bad = [p for p, (c, _) in cls.items() if c in ("PART", "MISSING")]
    if not bad:
        return "IN", cls, 0.0
    badsh = sum(files[p].get("n_sh", 0) for p in bad)
    miss = [p for p in bad if cls[p][0] == "MISSING"]
    misssh = sum(files[p].get("n_sh", 0) for p in miss)
    # share of the branch's new content that main lacks: missing shingles outright, half credit
    # for partly covered files
    lacking = sum(files[p].get("n_sh", 0) * (1 - (cls[p][1] if cls[p][1] is not None else 0)) for p in bad)
    share = lacking / tot if tot else 1.0
    if misssh * 2 >= tot and miss:
        return "MISSING", cls, share
    return "PART", cls, share


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("analysis")
    ap.add_argument("--files", action="store_true")
    ap.add_argument("--json")
    a = ap.parse_args()
    A = json.load(open(a.analysis))
    out = {}
    for b, r in sorted(A.items()):
        if "error" in r:
            continue
        c, cls, share = branch_class(r["files"])
        out[b] = dict(suggest=c, lacking_share=round(share, 3),
                      files={p: dict(cls=x[0], cov=None if x[1] is None else round(x[1], 3),
                                     n_sh=r["files"][p].get("n_sh"),
                                     n_sh_same=r["files"][p].get("n_sh_same"),
                                     n_added=r["files"][p].get("n_added"),
                                     n_missing=r["files"][p].get("n_missing"))
                             for p, x in cls.items()})
        print(f"{b:46s} {c:8s} lacking={share:5.2f}")
        if a.files:
            for p, x in cls.items():
                v = r["files"][p]
                print(f"      {x[0]:8s} cov={'  - ' if x[1] is None else format(x[1], '.2f')} "
                      f"sh={v.get('n_sh', '-')} same={v.get('n_sh_same', '-')} "
                      f"lines={v.get('n_added', '-')}/{v.get('n_missing', '-')}  {p}")
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
