#!/usr/bin/env python3
"""Compare the refine reruns of run_all.sh with the stored files, by the audit's rules (I1158-dh370/audit/audit_run.py compare).
    compare_rerun.py compare TREE [PROOF]     rerun tag -> stored name, per file: status, size of the difference
    compare_rerun.py selftest PROOF           controls (a)-(c): must report equal, differs, differs
PROOF is the checkout's solver/proof (its step5_compare is imported); the audit folder is found beside this one."""
import json
import os
import re
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIT = os.path.join(HERE, "..", "..", "I1158-dh370", "audit")
PROOF = os.path.expanduser(sys.argv[3] if len(sys.argv) > 3 else "~/Source/choptuik-1158nr/solver/proof")
if sys.argv[1] == "selftest":
    PROOF = os.path.expanduser(sys.argv[2])
sys.path.insert(0, PROOF)
sys.path.insert(0, AUDIT)
import audit_run as AR  # noqa: E402

PAIRS = [("M3_b", "rrb"), ("M3_c", "rrc"), ("M5_a", "rra"), ("M5_b", "rrb"), ("M5_c", "rrc"), ("M5_d", "rrd")]


def files(name, tag):
    M = name[1]
    for kind, ext in (("data", ".json"), ("logs", ".log")):
        yield (f"{kind}/A_M_refine_M{M}_{tag}{ext}", f"{kind}/A_M_refine_M{M}_{name[3:]}{ext}")
    yield (f"logs/A_M_refine_{name}_{tag}_stdout.log", f"logs/A_M_refine_{name}_stdout.log")   # run_refine.sh's name for the stdout


def split_json(n, o):
    a, b = AR.sc.load_leaves(n), AR.sc.load_leaves(o)
    a, b = ({k: v for k, v in d.items() if not AR.TIMEKEY.search(str(k))} for d in (a, b))
    top = lambda ks: sorted({re.sub(r"\[\d+\]", "", k.split("/", 3)[-1] if k.startswith("/history") else k).split("/")[-1] for k in ks})
    shared = [k for k in a if k in b and a[k] != b[k]]
    return {"shared_differ": len(shared), "only_new": len([k for k in a if k not in b]), "only_new_keys": top([k for k in a if k not in b]),
            "only_stored": len([k for k in b if k not in a]), "shared_example": shared[:2]}


def compare(tree):
    bad = 0
    for name, tag in PAIRS:
        for new, old in files(name, tag):
            n, o = os.path.join(tree, "solver/proof", new), os.path.join(PROOF, old)
            r = AR.compare(n, o, {})
            if r["status"] != "equal" and new.endswith(".json") and os.path.exists(n):
                r.update(split_json(n, o))                          # where the leaves differ: shared, only new, only stored
            if r["status"] != "equal":
                bad += 1
            print(f"{old:42s} {r['status']:10s} " + json.dumps({k: v for k, v in r.items() if k != "status"})[:300])
    print("differing files:", bad)
    return bad


def selftest():
    T = tempfile.mkdtemp(prefix="cmp_selftest_")
    stored_log = os.path.join(PROOF, "logs/A_M_refine_M3_b.log")
    stored_json = os.path.join(PROOF, "data/A_M_refine_M3_b.json")
    a = AR.compare(stored_log, stored_log, {})["status"]
    txt = open(stored_log).read()
    i = txt.index("p_out = ") + len("p_out = ") + 20
    mut = os.path.join(T, "mut.log")
    open(mut, "w").write(txt[:i] + ("7" if txt[i] != "7" else "3") + txt[i + 1:])
    b = AR.compare(mut, stored_log, {})["status"]
    d = json.load(open(stored_json))
    s = d["history"][0]["Dg"][0][0]
    d["history"][0]["Dg"][0][0] = s[:-1] + ("7" if s[-1] != "7" else "3") if s[-1].isdigit() else s + "1"
    mj = os.path.join(T, "mut.json")
    json.dump(d, open(mj, "w"), indent=1)
    c = AR.compare(mj, stored_json, {})["status"]
    print("selftest: (a) stored vs itself:", a, "| (b) one p_out digit changed:", b, "| (c) one Dg digit changed:", c)
    ok = (a, b, c) == ("equal", "differs", "differs")
    print("selftest", "PASS" if ok else "FAIL")
    shutil.rmtree(T)  # a mkdtemp directory made above, not a variable path from outside
    return 0 if ok else 1


if __name__ == "__main__":
    if sys.argv[1] == "selftest":
        sys.exit(selftest())
    sys.exit(1 if compare(sys.argv[2]) else 0)
