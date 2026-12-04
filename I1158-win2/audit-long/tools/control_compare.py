#!/usr/bin/env python3
"""Controls for audit_run_win.compare on this batch's own outputs.

    control_compare.py UNITS_PY OUTDIR [--stored=CHECKOUT/solver/proof]

For every compared file of every unit with a result in OUTDIR/results:
  identity   the new file, copied, compared with the stored file again: the same status as the run's;
  mutation   (only for a file that compared equal) one number of the new file changed in its last digit, the copy compared with
             the stored file: it must say `differs`. Numbers are tried longest first; the first one the comparison reacts to is
             reported (a number in a masked place, a run time, does not fire, and is skipped).
A file for which no mutation fires is reported NO FIRE. Exit 1 if any equal file has no firing mutation or an identity differs.
"""
import json
import os
import re
import shutil
import sys
import tempfile
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audit_run_win as A  # noqa: E402

NUM = re.compile(r"\d+\.\d+(?:[eE][-+]?\d+)?|\d{4,}")


def mutate_text(txt, k):
    toks = sorted(NUM.finditer(txt), key=lambda m: (-len(m.group()), m.start()))
    if k >= len(toks):
        return None, None
    m = toks[k]
    s = m.group()
    d = s[-1] if s[-1].isdigit() else None
    if d is None:
        return None, None
    new = s[:-1] + str((int(d) + 3) % 10)
    return txt[:m.start()] + new + txt[m.end():], f"{s} -> {new}"


def main():
    spec = importlib.util.spec_from_file_location("units", sys.argv[1])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out = os.path.abspath(sys.argv[2])
    stored_root = A.CHECKOUT
    for a in sys.argv[3:]:
        if a.startswith("--stored="):
            stored_root = a.split("=", 1)[1]
    bad = 0
    rows = []
    tmp = tempfile.mkdtemp(prefix="ctl_", dir=out)
    for u in m.UNITS:
        rp = os.path.join(out, "results", u["id"] + ".json")
        if not os.path.exists(rp):
            continue
        res = json.load(open(rp))
        for o in u["outs"]:
            name, stored, opts = (o, o, {}) if isinstance(o, str) else (o[0], o[1] if len(o) > 1 and o[1] else o[0],
                                                                         o[2] if len(o) > 2 else {})
            newp = os.path.join(out, "new", u["id"], name.replace("/", "__"))
            if not os.path.exists(newp):
                rows.append((u["id"], stored, res["files"][stored]["status"], "no new file", "-"))
                continue
            old = os.path.join(stored_root, stored)
            ident = A.compare(newp, old, opts)
            st = res["files"][stored]["status"]
            idn = "same" if ident["status"] == st else f"CHANGED {ident['status']}"
            if idn != "same":
                bad += 1
            mut = "n/a (differs already)"
            if st == "equal":
                ext = os.path.splitext(newp)[1]
                if ext == ".npz":
                    mut = "n/a (npz)"
                else:
                    txt = open(newp, "rb").read().decode("utf-8", "replace")
                    mut = "NO FIRE"
                    for k in range(60):
                        t2, what = mutate_text(txt, k)
                        if t2 is None:
                            break
                        cp = os.path.join(tmp, "m" + ext)
                        open(cp, "wb").write(t2.encode("utf-8"))
                        try:
                            r = A.compare(cp, old, opts)
                        except Exception:  # noqa: BLE001  a mutation that breaks the parser is not a reaction of the comparison
                            continue
                        if r["status"] == "differs":
                            mut = f"fires at try {k + 1} ({what})"
                            break
                    if mut == "NO FIRE":
                        bad += 1
            rows.append((u["id"], stored, st, idn, mut))
    shutil.rmtree(tmp)
    w = max(len(r[1]) for r in rows) if rows else 10
    print(f"{'file':{w}}  run  identity  mutation")
    for uid, stored, st, idn, mut in rows:
        print(f"{stored:{w}}  {st:8s} {idn:9s} {mut}   [{uid}]")
    print("controls:", "ALL FIRE" if not bad else f"{bad} PROBLEM(S)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
