#!/usr/bin/env python3
"""One status per stored output under solver/proof (data/, logs/, lemma*_runs*/, top-level logs and records).

    classify.py [REPO] [F3DIR] > audit.tsv        (the per-family summary goes to stderr)

REPO is the checkout the units compared against (default ~/Source/choptuik-1158); F3DIR the step 5 run
I1159-dh370/step5-F3 of the raw repository (commit 2ab9d5f4, not main: a comparison with it says nothing about main).
A stored file gets the result of the newest batch that wrote it (rank below); files shared by several drivers are
compared as a union of the drivers' outputs; files no unit ran get a reason from SKIP.
"""
import collections
import csv
import fnmatch
import glob
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
REPO = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else "~/Source/choptuik-1158")
F3 = os.path.expanduser(sys.argv[2] if len(sys.argv) > 2 else "~/Source/choptuik-large-d-raw/I1159-dh370/step5-F3")
PROOF = os.path.join(REPO, "solver", "proof")
import audit_run as A  # noqa: E402

RANK = {"b": 1, "a": 2, "c": 3, "d": 4, "e": 5, "f": 6, "g": 7, "h": 8, "i": 9, "j": 10}
rows = list(csv.DictReader(open(os.path.join(HERE, "outputs2.tsv")), delimiter="\t"))
review = [l.strip() for l in open(os.path.join(HERE, "review_files.txt")) if l.strip()]
eqlogs = set(open(os.path.join(HERE, "eq.txt")).read().split())
inv = {r["file"]: r for r in csv.DictReader(open(os.path.join(HERE, "inv_f3.tsv")), delimiter="\t")}

# unit registry: id -> (batch, unit)
units = {}
for p in sorted(glob.glob(os.path.join(HERE, "units_*.py"))):
    b = os.path.basename(p)[len("units_"):-3]
    spec = importlib.util.spec_from_file_location("u" + b, p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    for u in m.UNITS:
        units[u["id"]] = (b, u)


def rank(uid):
    return RANK.get(units[uid][0], 2) if uid in units else 2     # b8_chain and other collectors rank as batch a


cand = collections.defaultdict(list)                              # stored file -> [(rank, id, result, verdict)]
for p in sorted(glob.glob(os.path.join(HERE, "results", "*.json"))):
    r = json.load(open(p))
    for f, v in r["files"].items():
        cand[f].append((rank(r["id"]), r["id"], r, v))


def norm(path, skip_first=False):
    ls = A.sc.norm_text(path, False)
    if skip_first and ls and ls[0].startswith("# "):
        ls = ls[1:]
    return [A.PATHS.sub("", A.PYV.sub("python 3", A.WROTE.sub(r"\1 P", A.HDR.sub("fixed_point_M.py, sha256 H",
            A.TIM2.sub("Ts", x))))).rstrip() for x in ls if not A.WRAP.match(x) and x.strip()]


# stored logs written by several drivers: every stored line must come from a driver and every driver line be stored
UNION = {"b3_checks_all.log": {"free": {"ALL AS EXPECTED"}}, "b7_point.log": {"free": set()}}


def union_cmp(f):
    mine = [(i, r) for _, i, r, v in cand[f] if units.get(i, ("a",))[0] != "b"]
    new = []
    for i, _ in mine:
        u = units[i][1]
        for o in u["outs"]:
            name, stored = (o, o) if isinstance(o, str) else (o[0], (o[1] if len(o) > 1 and o[1] else o[0]))
            if stored == f:
                new += norm(os.path.join(HERE, "new", i, name.replace("/", "__")))
    st = norm(os.path.join(PROOF, f))
    free = UNION[f]["free"]
    sn, ss = set(new) - free, set(st) - free
    return {"status": "equal" if sn == ss else "differs", "lines": len(st), "differ": len(sn ^ ss),
            "kind": f"union of {len(mine)} drivers: {len(ss - sn)} stored lines missing, {len(sn - ss)} new lines extra"}


# verdict lines of mutations_M.py: name, expectation, exit, OK/MISMATCH
VERD = re.compile(r"^(\S+)\s+expected (.+?)\s+exit (-?\d+): (OK|MISMATCH)")


def verdicts(path):
    out = {}
    for l in open(path, errors="replace"):
        m = VERD.match(l)
        if m:
            out[m.group(1)] = m.groups()[1:]
    return out


# stored files that are one section of an inventory step's log
F3_VERDICTS = {f: "mutations_M_all" for f in ("lemmas_M_runs/mutations_cheap.log", "lemmas_M_runs/mutations_cover.log",
                                              "lemmas_M_runs/mutations_jump.log")}
F3_PAIR = {"lemmas_M_runs/lemma6a_M3_cert.log": "jump_M3"}
F3_CONTAINS = ("lemmas_M_runs/cover_M3_cert_rowsA.log", "lemmas_M_runs/cover_M3_cert_rowsB.log")
f3steps = {os.path.basename(p)[:-4]: norm(p, True) for p in sorted(glob.glob(os.path.join(F3, "step_logs", "*.log")))}

# (glob, status, reason) for stored files no unit ran
SKIP = [
    ("*_preP2b*", "skipped", "pre-fix record kept on purpose (before the P2b fix); not an output of main's code"),
    ("M5_PROGRESS.txt", "skipped", "hand-kept progress note, not a command's output"),
    ("b3_ball_radii.log", "not reproducible", "no command recorded"),
    ("b3_roottest_M3_x1.log", "not reproducible", "no command recorded"),
    ("b3_checks_all_taylor.log", "skipped", "log of a killed run; its completed parts are b3_checks_all_taylor_mut.log"),
    ("b3_outer_M3_K100.*", "skipped", "stored run took 2243 s (over 30 min)"),
    ("data/detla_perron_gap.json", "skipped", "recorded planted input of the detla check (e_detla_record reads it)"),
    ("lemma6b1_runs/rows.log", "skipped", "178 discs, hours (rows --j=J for each J; row_11 was run)"),
    ("lemma6b1_runs_M3/*", "skipped", "hull method of 6b1, kept for the record (fails on row 11); hours"),
    ("lemmas_M_runs/cover_M3_ray*.log", "skipped", "hull method run, kept for the record; hours"),
    ("lemmas_M_runs/cover_M3_row11*.log", "skipped", "hull method run, kept for the record; long"),
    ("lemmas_M_runs/cover_M3_cert_ray.log", "skipped", "M = 3 ray of the certified cover (inventory step cover_M3_ray, hours)"),
    ("lemmas_M_runs/cover_M3_cert_row11.log", "skipped", "M = 3 row 11 of the certified cover (inventory step cover_M3_row11, hours)"),
    ("lemmas_M_runs/lemma6a_pilot_M3_*", "skipped", "NOT rigorous pilots (double-precision B1), about 1 h"),
    ("logs/A_M2_box_M5_1e-10_mut_*.log", "skipped", "M = 5 box run, about 37 min"),
    ("logs/A_M2_d2check_M5_1e-10_mut_*.log", "skipped", "reads the skipped M = 5 mutated box"),
    ("logs/A_M2_d2mid_M5_1e-10_mut_*.log", "skipped", "reads the skipped M = 5 mutated box"),
    ("logs/A_M2_krawczyk_M5_1e-10_mut_*.log", "skipped", "reads the skipped M = 5 mutated box"),
    ("logs/A_M2_pilot_M5_1e-9.log", "skipped", "pilot (timing and a stopped run)"),
    ("logs/A_M_pilot_M5.log", "skipped", "pilot (timing and a stopped run)"),
    ("logs/A_M_box_M5_1e-12[ab].log", "skipped", "M = 5 box run, hours"),
    ("logs/A_M_box_M5_3e-11.log", "skipped", "M = 5 box run, hours"),
    ("logs/A_M_plan_M3.log", "not reproducible", "the iterate state the plan started from is not stored"),
    ("logs/A_M_plan_M5_it0.log", "not reproducible", "the iterate state the plan started from is not stored"),
    ("logs/A_M_refine_M3_b*.log", "not reproducible", "no documented command (centres are a numerical choice); M3 a ran: see its row"),
    ("logs/A_M_refine_M3_c.log", "not reproducible", "no documented command (centres are a numerical choice)"),
    ("logs/A_M_refine_M5_*.log", "not reproducible", "no documented command (centres are a numerical choice)"),
    ("trunc_hier_M5*", "skipped", "about 85 min"),
]

# causes for files that differ or do not reproduce, where one was found
NOTES = [
    ("b7_*", "radii and margins of the b7 chain move (la default 1f88b37a and the platform; #1158); the midpoints are equal"),
    ("b7_adjoint.*", "state radius at 0.09 6.24e-08 stored, 5.43e-08 here; chi relative radius 2.30e-4 to 1.95e-4; chi midpoints equal to 1e-14 relative"),
    ("validated_int_krawczyk_1e-9.json", "same cause as b7_box: radii move by ~1e-3"),
    ("logs/A_M2_structure_M[35].log", "float64 np.linalg.inv of D1 (cond 1.6e15 at M = 5): the (o,oo) block is platform-dependent"),
    ("logs/start_cover_M3_1e-9.log", "DISCREPANCY: the stored log (fixed_point_M.py 589e5a81) has N 94, main's (1f1945fa) takes N 95 for this box; with --rerun main passes with N 95 (values at N 94 and 95 agree to 3.5e-67), without it main prints NOT COVERED because N is not the row's 94"),
    ("lemmas_M_runs/arc_diagnostic_M*_row11.log", "script changed since the log was made"),
    ("lemmas_M_runs/probe_M3.log", "script changed since the log was made"),
    ("lemmas_M_runs/fixed_point_guards.log", "script changed: main prints 16 more guards (35 against 19; one stored message is a prefix of the new one)"),
    ("lemmas_M_runs/estimate_M3.*", "script changed; planning estimates"),
    ("lemmas_M_runs/lemma6_sector_M[35]_*.log", "one check's label text changed in the script, numbers equal"),
    ("trunc_hier_M[13]_*.json", "main's file has a new `dps` key; every other leaf equal"),
    ("logs/A_M2_selftest*.log", "main prints extra lines; the residual 3.5e-49 moves to 5.2e-49"),
    ("lemmas_M_runs/zero_M[35].*", "residuals of the double-precision zeros sit at roundoff (conditioning), so their relative change is ~1"),
    ("lemmas_M_runs/check_m1.log", "a roundoff-size diagnostic (8e-17 stored, 6e-51 here)"),
    ("lemmas_M_runs/lemma6a_M3_cert.log", "the stored log predates the regenerated JSON: rho_6a 4.135e-02 stored, 4.121e-02 in F3's step log (3.4e-3 relative)"),
    ("logs/A_M_recheck_M3_1e-9.log", "last digit of two interval endpoints"),
    ("logs/entire_cert_rig_K17.log", "second run was --rho=1e-2 (script default is now 1e-3); imaginary radius 6.85e-14 to 5.43e-14"),
    ("logs/A_M_refine_M3_a*.log", "stored command not recovered: this form gives 193 steps against the stored 98"),
    ("data/A_M_refine_M3_a.json", "stored command not recovered; the centre is a numerical choice"),
    ("b3_crosscheck_M*.log", "double-precision diagnostics near 1e-16: a few entries change in their digits, verdicts unchanged"),
    ("b3_crosscheck_m1.log", "double-precision diagnostic: 3.08e-14 stored, 3.32e-14 here, verdict unchanged"),
    ("b5_bounds_k0.3_Z0.0085.json", "last digits (7e-16)"),
    ("b5_label.json", "last digits (1.7e-15)"),
    ("lemma6_sector_1e-9.json", "last digits (1.7e-15)"),
    ("logs/entire_cert_omega_real.json", "last digits (7.4e-16)"),
    ("b8m_lc_K4.*", "last digits (1e-14), verdicts unchanged"),
    ("b8m_lc_numcheck_n1e3.log", "a roundoff-size diagnostic: 1.15e-20 stored, 1.40e-20 here, verdict unchanged"),
    ("b8m_numcheck_*.log", "roundoff-size diagnostics (5.8e-15 stored, 1.1e-14 here; 3.34e-4 and 3.36e-4), verdicts unchanged"),
    ("b8m_numcheck_n1000.npz", "arrays of the numerical check: largest relative change 7e-9"),
    ("lemma6b1_check_1e-9.json", "30 of 148 leaves move, largest 6.6e-6: cover radii and margins (upper bounds); cause not isolated"),
    ("lemma6b1_runs/control.log", "the uncertified discs' Lam, 1e13 to 1e42, moves by 7e-7; verdicts unchanged"),
    ("lemmas_M_runs/c1check_M3_cert.log", "two set radii move by 1% (5.46e-08 to 5.41e-08); every centre and offset still inside"),
    ("lemmas_M_runs/hier_M3_zero.log",
     "same zero to 10 digits (A, w/w_inf, F_3/F_1); the corrector takes 3 iterations against 2 (final |r_1| 3.1e-07 "
     "against 6.5e-08), and the run takes 76 s against 528 s"),
    ("lemmas_M_runs/probe_M3_row11_1e-3.log", "a radius moves by 3.6e-8 relative; verdicts unchanged"),
    ("logs/A_M2_diag1_*.log", "diagnostic matrices of the rigorous box move by up to 8% (M 3) and 34% (M 5); Krawczyk verdict and margins to 3 digits equal; cause not isolated"),
    ("logs/A_M_controls_M*.log", "relative margins move in the third digit (+0.863 to +0.864); every control verdict unchanged"),
    ("logs/A_M_crosscheck_M3.log", "a double-precision comparison: 8.5e-14 stored, 7.9e-14 here, AGREE; main words one label differently"),
    ("logs/A_M_crosscheck_M3_mutate.log", "the planted 1e-6 offset is found alike (5.5e-06, DISAGREE); main words one label differently"),
    ("logs/A_M_m1.log", "validated-integration state radii move by 1% to 8% late in the arc (2.18e-22 to 2.01e-22) and margins in the third digit; main prints a new count of rejected steps; verdicts unchanged"),
    ("logs/A_M_m1_stdout.log", "enclosure radii move by 4% to 6% (2.05e-11 to 1.97e-11) and margins in the third digit (+0.863 to +0.864); verdicts unchanged"),
    ("logs/A_M_m1_mutate_m1ref.log", "enclosure radii move by 4% to 6% (2.05e-11 to 1.97e-11) and margins in the third digit (+0.863 to +0.864); verdicts unchanged"),
    ("logs/entire_cert_rig_K18.log", "the 1e-5-sized imaginary part's radius moves from 2.75e-13 to 2.89e-13; the certified bound is equal"),
]


# stored files that part 1 of #1158 produced at main (not rerun again here)
PART1 = {
    "lemma6_path_box_1e-9.json": "regenerated at main in part 1 and committed (9e6d3364); raw path_regen/",
    "lemma6_jump_1e-9.json": "regenerated at main in part 1 and committed (47123740); raw path_regen/",
    "lemma6_path_point.json": "step 5 at main in part 1: equal to the committed file (raw step5-path/)",
}


def note_for(f):
    return "; ".join(n for g, n in NOTES if fnmatch.fnmatch(f, g))


VKEY = re.compile(r"PASS|FAIL|caught|True|False|certified|OK|MISMATCH|must|holds|established")
NUMS = re.compile(r"[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?")


def newpath(uid, f):
    if uid in units:
        for o in units[uid][1]["outs"]:
            name, stored = (o, o) if isinstance(o, str) else (o[0], (o[1] if len(o) > 1 and o[1] else o[0]))
            if stored == f:
                return os.path.join(HERE, "new", uid, name.replace("/", "__"))
    c = os.path.join(HERE, "new", "chain", f)           # outputs of the chained units, written in the work copy
    return c if os.path.exists(c) else os.path.join(HERE, "..", "audit_work", "repo", "solver", "proof", f)


def verdict_same(uid, f):
    """True when the lines that carry a verdict are the same with numbers masked, None when not checkable."""
    n = newpath(uid, f)
    if f.endswith((".json", ".npz")) or not os.path.exists(n):
        return None
    mask = lambda ls: sorted(NUMS.sub("#", x) for x in ls if VKEY.search(x))
    return mask(norm(n)) == mask(norm(os.path.join(PROOF, f)))


def size(v):
    parts = []
    if "max_rel" in v:
        parts.append(f"max rel {v['max_rel']:.2g}")
    n = v.get("lines", v.get("leaves"))
    if "differ" in v and n:
        unit = "lines" if "lines" in v else "leaves"
        parts.append(f"{v['differ']} of {n} {unit}")
    if v.get("structural"):
        parts.append(f"{v['structural']} structural")
    if v.get("kind"):
        parts.append(v["kind"])
    return "; ".join(parts)


def family(f):
    if f.startswith("review"):
        return "review_*"
    if "/" in f:
        d = f.split("/")[0]
        return d + "/"
    m = re.match(r"(b3|b5|b7|b8m|trunc|lemma6|validated|family|M5)", f)
    return {"validated": "other", "family": "other", "M5": "other", "lemma6": "lemma6*"}.get(m.group(1), m.group(1)) if m else "other"


out = []
byfile = {r["file"]: r for r in rows}
for f in [r["file"] for r in rows] + review:
    r = byfile.get(f, {"file": f, "bytes": os.path.getsize(os.path.join(PROOF, f)), "inventory": "no", "command_line": "",
                       "doc": "", "added_in": "", "added_subject": ""})
    invname = ""
    if r["inventory"].startswith("output of "):
        invname = "step " + r["inventory"][len("output of "):]
    elif r["inventory"].startswith("not regenerated"):
        invname = r["inventory"]
    row = dict(file=f, family=family(f), bytes=r["bytes"], inventory=invname, status="", size="", note="", unit="",
               command=r["command_line"], doc=r["doc"], last_changed=r["added_in"])
    if f.startswith("review"):
        row.update(status="listed", note="review record, not regenerated")
    elif f.startswith("capd_check/"):
        row.update(status="listed", note="external code (CAPD), not built or run")
    elif f in UNION:
        v = union_cmp(f)
        top = sorted(cand[f], key=lambda c: c[0])[-1]
        row.update(status=v["status"], size=size(v) if v["status"] != "equal" else "", unit=top[1], command=top[2]["cmd"])
    elif f in cand:
        top = sorted(cand[f], key=lambda c: (c[0], c[1]))[-1]
        v = top[3]
        st = v["status"]
        row["unit"], row["command"] = top[1], top[2]["cmd"]
        if st == "equal":
            row["status"] = "equal"
        elif st == "differs":
            row.update(status="differs", size=size(v))
            vs = verdict_same(top[1], f)
            if vs is not None:
                row["size"] += "; verdict lines " + ("unchanged" if vs else "CHANGED")
        else:
            row.update(status="not reproducible", note=f"the command wrote {f}: {st}")
        if top[2].get("exit") != top[2].get("expected_exit"):
            row["note"] += f"exit {top[2].get('exit')}, expected {top[2].get('expected_exit')}; "
    elif f in PART1:
        row.update(status="equal", unit="part 1", note=PART1[f])
    elif f in F3_VERDICTS:
        a, b = verdicts(os.path.join(PROOF, f)), verdicts(os.path.join(F3, "step_logs", F3_VERDICTS[f] + ".log"))
        diff = [k for k in a if k in b and a[k] != b[k]]
        miss = [k for k in a if k not in b]
        bad = [k for k, x in a.items() if x[2] == "MISMATCH"]
        row.update(status="equal" if not diff and not bad else "differs", unit="F3 " + F3_VERDICTS[f],
                   size=f"{len(a)} verdict lines, {len(diff)} differ from F3's mutations_M_all, {len(bad)} MISMATCH in the stored log"
                        + (f" ({', '.join(bad)})" if bad else ""))
        row["note"] = "compared with F3 (commit 2ab9d5f4)"
    elif f in F3_PAIR:
        a, b = norm(os.path.join(PROOF, f)), f3steps[F3_PAIR[f]]
        v = A.cmp_text(os.path.join(F3, "step_logs", F3_PAIR[f] + ".log"), os.path.join(PROOF, f), True, rsubset=True)
        row.update(status=v["status"], size=size(v) if v["status"] != "equal" else "", unit="F3 " + F3_PAIR[f],
                   note="compared with F3 (commit 2ab9d5f4)")
    elif f in F3_CONTAINS:
        row.update(status="inventory", unit="F3 cover_M3_row*", note="contains F3's equal step logs of cover_M3_row0..6 (shares 0.69 to 0.78 of its lines)")
    elif f in eqlogs:
        st = norm(os.path.join(PROOF, f))
        hit = [k for k, v in f3steps.items() if v == st]
        row.update(status="inventory", unit="F3 " + (hit[0] if hit else "?"),
                   note="stdout of an inventory step: equal to F3's step log (commit 2ab9d5f4); main not rerun here")
    elif f in inv and inv[f]["status"] in ("equal", "differs"):
        row.update(status="inventory", unit="F3", note=f"in step5_inventory; F3 comparison: {inv[f]['status']}"
                   + (f" {inv[f]['detail'][:150]}" if inv[f]["status"] == "differs" else "") + "; main not rerun here")
    else:
        for g, s, why in SKIP:
            if fnmatch.fnmatch(f, g):
                row.update(status=s, note=why)
                break
        else:
            if r["inventory"].startswith("not regenerated"):
                row.update(status="skipped", note=r["inventory"])
            elif f in inv:
                row.update(status="inventory", unit="F3", note=f"in step5_inventory; F3 comparison: {inv[f]['status']}; main not rerun here")
            else:
                row.update(status="UNASSIGNED")
    extra = note_for(f)
    if extra and row["status"] in ("differs", "not reproducible", "skipped"):
        row["note"] = (row["note"] + "; " if row["note"] else "") + extra
    out.append(row)

cols = ["file", "family", "bytes", "inventory", "status", "size", "note", "unit", "command", "doc", "last_changed"]
w = csv.DictWriter(sys.stdout, cols, delimiter="\t", extrasaction="ignore", lineterminator="\n")
w.writeheader()
for row in out:
    w.writerow({k: str(v).replace("\t", " ").replace("\n", " ") for k, v in row.items()})

# per-family summary
fams = collections.OrderedDict()
for row in out:
    c = fams.setdefault(row["family"], collections.Counter())
    c["files"] += 1
    c["inv"] += bool(row["inventory"].startswith("step"))
    if row["status"] == "differs":
        mr = re.search(r"max rel ([0-9.e+-]+)", row["size"])
        small = mr is not None and float(mr.group(1)) <= 1e-6 and "structural" not in row["size"]
        c["differs_small" if small else "differs_big"] += 1
    else:
        c[row["status"]] += 1
tot = collections.Counter()
hdr = ["files", "inv", "equal", "differs_small", "differs_big", "not reproducible", "skipped", "inventory", "listed", "UNASSIGNED"]
print("family\t" + "\t".join(hdr), file=sys.stderr)
for fam, c in sorted(fams.items()):
    tot.update(c)
    print(fam + "\t" + "\t".join(str(c[h]) for h in hdr), file=sys.stderr)
print("total\t" + "\t".join(str(tot[h]) for h in hdr), file=sys.stderr)
