#!/usr/bin/env python3
"""Every number quoted in the c1check paragraph of proof/A_lemmas_M.md (and the c1_tol docstring), read back from the logs.

    python3 check_quoted.py [--selftest]  [--doc PATH] [--logs DIR] [--repo DIR]

The paragraph's two tables are parsed from the document, so a changed cell is compared, not a copy of it. The logs are
~/out1081/logs (my earlier run, to be raw I1081-t5/logs). Exit 0 only if every item agrees at the quoted precision.
--selftest then changes one quoted cell (a last digit, a verdict, a log name) in memory and demands that the check fail.
"""
import json, os, re, sys

HOME = os.path.expanduser("~")
a = sys.argv
opt = lambda k, d: a[a.index(k) + 1] if k in a else d        # noqa: E731
DOC = opt("--doc", HOME + "/w1081b/proof/A_lemmas_M.md")
LOGS = opt("--logs", HOME + "/out1081/logs")
REPO = opt("--repo", HOME + "/w1081b/solver/proof")

SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")


def num(t):
    """'3.7×10⁻¹⁰' -> 3.7e-10, '10⁻¹¹' -> 1e-11, '0.335' -> 0.335, '0' -> 0"""
    t = t.strip().replace("**", "")
    m = re.fullmatch(r"([0-9.]+)×10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)", t)
    if m:
        return float(m.group(1) + "e" + m.group(2).translate(SUP))
    m = re.fullmatch(r"10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)", t)
    if m:
        return float("1e" + m.group(1).translate(SUP))
    return float(t)


def sig(x, n):
    return float(f"{x:.{n - 1}e}")


def table_after(text, header_start):
    """rows (list of cell lists) of the markdown table whose header line starts with header_start"""
    lines = text.splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith(header_start))
    rows = []
    for l in lines[i + 2:]:
        if not l.startswith("|"):
            break
        rows.append([c.strip() for c in l.strip().strip("|").split("|")])
    return rows


def logpath(name):
    name = name.strip("`")
    return os.path.join(REPO, "..", "..", name) if name.startswith("lemmas_M_runs/") and False else (
        os.path.join(REPO, name) if name.startswith("lemmas_M_runs/") else os.path.join(LOGS, name))


def scan_json(name):
    t = open(os.path.join(LOGS, name), encoding="utf-8").read()
    return json.loads(t[t.index("JSON ") + 5:].splitlines()[0])


def run(doc, selftest_note=""):
    items = []                                   # (label, computed, quoted, tol, ok_text)

    def add(label, got, quoted, rel=None, absn=None, exact=False):
        if exact:
            ok = got == quoted
        elif rel is not None:
            ok = abs(got - quoted) <= rel * abs(quoted) + (absn or 0)
        else:
            ok = abs(got - quoted) <= (absn or 0)
        items.append((label, got, quoted, ok))

    cen = {"fundamental": "fund", "excited 1": "exc1", "excited 2": "exc2"}
    # --- table 2: the nov control
    rows = table_after(doc, "| centre | h | inflation | `nov` |")
    assert len(rows) == 10, len(rows)
    for c, h, infl, verdict, ex, ratio, log in rows:
        tag = f"{c} h={h}"
        lp = logpath(log)
        if not os.path.exists(lp):
            items.append((tag + ": log exists " + log, None, None, False)); continue
        t = open(lp, encoding="utf-8").read()
        m = re.search(r"smallest excess of an off-centre point over the centre set: ([0-9.e+-]+), inflation ([0-9.e+-]+)", t)
        add(tag + ": printed smallest excess", float(m.group(1)), sig(num(ex), 2) if num(ex) else 0.0, rel=1e-9)
        add(tag + ": printed inflation", float(m.group(2)), sig(num(infl), 2), rel=1e-9)
        fires = "True (must be True)" in t
        quoted_fires = verdict.strip("*") == "fires"
        add(tag + ": verdict", fires, quoted_fires, exact=True)
        ex_exit = re.search(r"^exit (\d+)", t, re.M)
        if not quoted_fires:
            add(tag + ": exit 3", int(ex_exit.group(1)), 3, exact=True)
        hh = num(h)
        sc = {1.1e-9: "scan2_%s_h1.1e-9.txt", 1e-9: "scan2_%s_h1e-9.txt", 1e-11: "scan2_%s_h1e-11.txt",
              1e-12: "scan2_%s_h1e-12.txt", 1e-13: "scan2_%s_h1e-13.txt"}[hh] % cen[c]
        J = scan_json(sc)
        add(tag + ": excess/h (" + sc + ")", J["exN_over_h"], num(ratio), absn=0.0005 if num(ratio) else 1e-12)
        add(tag + ": h in the scan file", float(J["h"]), hh, rel=1e-9)
        add(tag + ": inflation = c1_tol(h)", J["tol"], num(infl), rel=1e-9)
    # --- table 1: r_c and the smallest column
    rows = table_after(doc, "| centre | r_c, row 1 |")
    assert len(rows) == 3
    for c, r1, r6, r9, r11, vmin, fl in rows:
        J = scan_json(f"scan2_{cen[c]}_h1e-9.txt")["rows"]
        for rr, q in (("1", r1), ("6", r6), ("9", r9), ("11", r11)):
            add(f"r_c {c} row {rr}", sig(J[rr]["r_c"], 2), sig(num(q), 2), rel=1e-9)
        add(f"smallest column {c} (row 1)", J["1"]["Vmin"], num(vmin), absn=0.0005)
        add(f"smallest column is the minimum over rows {c}", min(J[k]["Vmin"] for k in J), J["1"]["Vmin"], rel=1e-12)
    # --- prose numbers
    F13 = scan_json("scan2_fund_h1e-13.txt")["rows"]
    prose = [("1.9×10⁻¹³", F13["11"]["exC0"], 2), ("3.2×10⁻¹⁴", F13["1"]["exN_min"], 2), ("6.7×10⁻¹⁴", F13["6"]["exN_min"], 2),
             ("1.8×10⁻¹³", F13["9"]["exN_min"], 2)]
    for q, v, n in prose:
        assert q in doc, q
        add(f"prose {q} (fundamental h=1e-13)", sig(v, n), sig(num(q), n), rel=1e-9)
    assert "8.9×10⁻¹³" in doc
    add("prose 8.9e-13: row 11 moved points' smallest excess", sig(F13["11"]["exN_min"], 2), 8.9e-13, rel=1e-9)
    for h_ in ("1.1e-9", "1e-9", "1e-11", "1e-13"):
        J = scan_json(f"scan2_fund_h{h_}.txt")["rows"]
        add(f"exC0 row 11 at h={h_} is 1.9e-13 (the quoted two digits)", sig(J["11"]["exC0"], 2), 1.9e-13, rel=1e-9)
        for rr in ("1", "6", "9", "11"):
            add(f"r_c row {rr} at h={h_}: same to six digits as at 1e-13", J[rr]["r_c"], F13[rr]["r_c"], rel=1e-6)
    E2 = scan_json("scan2_exc2_h1e-12.txt")["rows"]
    assert "2.9×10⁻¹² and 1.0×10⁻¹¹" in doc and "9.6×10⁻¹² and\n3.1×10⁻¹¹" in doc
    add("prose 2.9e-12 (exc2 row 9, h=1e-12)", sig(1e-12 * E2["9"]["Vmin"], 2), 2.9e-12, rel=1e-9)
    add("prose 1.0e-11 (exc2 row 11, h=1e-12)", sig(1e-12 * E2["11"]["Vmin"], 2), 1.0e-11, rel=1e-9)
    add("prose r_c exc2 row 9", sig(E2["9"]["r_c"], 2), 9.6e-12, rel=1e-9)
    add("prose r_c exc2 row 11", sig(E2["11"]["r_c"], 2), 3.1e-11, rel=1e-9)
    # stored log of the repository: set radius = r_c + inflation at row 11
    st = open(os.path.join(REPO, "lemmas_M_runs/c1check_M3_cert_nov.log"), encoding="utf-8").read()
    m = re.search(r"row 11 .*?set radius ([0-9.e+-]+);", st)
    add("stored c1check_M3_cert_nov.log row 11 set radius 1.42e-11", float(m.group(1)), 1.42e-11, rel=1e-9)
    add("... = r_c (4.2e-12) + 1e-11", 4.2e-12 + 1e-11, float(m.group(1)), rel=0.01)
    assert "1.42×10⁻¹¹ = 4.2×10⁻¹² + 10⁻¹¹" in doc
    add("stored log: the centre is in at every row", st.count("centre in,"), 4, exact=True)
    f13 = open(os.path.join(LOGS, "c1_fund_h13_nov.log"), encoding="utf-8").read()
    add("h=1e-13 fundamental nov: centre OUT only at row 11",
        re.findall(r"^row (\d+) .*?centre (in|OUT),", f13, re.M), [("1", "in"), ("6", "in"), ("9", "in"), ("11", "OUT")], exact=True)
    f11 = open(os.path.join(LOGS, "c1_fund_h11_nov.log"), encoding="utf-8").read()
    add("h=1e-11 fundamental nov: centre in at every row", f11.count("centre in,"), 4, exact=True)
    # the rows of the excited runs the text names: every off-centre point in at rows 9 and 11 (and 6 at 1e-13)
    def allin(name, row):
        t = open(os.path.join(LOGS, name), encoding="utf-8").read()
        l = [l for l in t.splitlines() if l.startswith(f"row {row} ")][0]
        return "OUT" not in l
    add("exc2 h=1e-12: rows 9, 11 all in", (allin("c1_exc2_h12_nov.log", 9), allin("c1_exc2_h12_nov.log", 11)), (True, True), exact=True)
    add("exc2 h=1e-12: row 6 not all in", allin("c1_exc2_h12_nov.log", 6), False, exact=True)
    for nm in ("c1_exc1_h13_nov.log", "c1_exc2_h13_nov.log"):
        add(f"{nm}: rows 6, 9, 11 all in", tuple(allin(nm, r) for r in (6, 9, 11)), (True, True, True), exact=True)
    for nm in ("c1_fund_h11_nov_c1tol1e11.log", "exc1_h11_new_nov_c1tol1e-11.log", "exc2_h11_new_nov_c1tol1e-11.log"):
        t = open(os.path.join(LOGS, nm), encoding="utf-8").read()
        add(f"fixed 1e-11 at h=1e-11: {nm} exit 3", int(re.search(r"^exit (\d+)", t, re.M).group(1)), 3, exact=True)
        assert nm in doc
    # the open choice: where 0.1 h equals the centre's excess
    add("open choice: 0.1 h = exC0 at h = 1.9e-12 (about 2e-12)", sig(F13["11"]["exC0"] / 0.1, 2), 1.9e-12, rel=1e-9)
    # c1_tol docstring numbers
    add("docstring 6.5e-15 (M = 5 plain largest excess)",
        float(re.search(r"largest excess of a point over its set: ([0-9.e+-]+)", open(os.path.join(LOGS, "m5_new.log")).read()).group(1)), 6.5e-15, rel=1e-9)
    return items


def report(items):
    bad = [i for i in items if not i[3]]
    return bad


if __name__ == "__main__":
    doc = open(DOC, encoding="utf-8").read()
    items = run(doc)
    bad = report(items)
    print(f"{len(items) - len(bad)} of {len(items)} items agree")
    for l, g, q, ok in bad:
        print("   FAIL", l, "computed", g, "quoted", q)
    rc = 1 if bad else 0
    if "--selftest" in a:
        muts = [
            ("a cell: smallest excess of excited 2 at 1e-9, 2.1 -> 2.2", "| excited 2 | 10⁻⁹ | 10⁻¹¹ | fires | 2.1×10⁻¹⁰", "| excited 2 | 10⁻⁹ | 10⁻¹¹ | fires | 2.2×10⁻¹⁰"),
            ("a verdict: excited 2 at 1e-12 'does not' -> 'fires'", "| excited 2 | 10⁻¹² | 10⁻¹³ | **does not** (exit 3)", "| excited 2 | 10⁻¹² | 10⁻¹³ | fires"),
            ("a ratio: fundamental 1e-13, 0.322 -> 0.332", "| 3.2×10⁻¹⁴ | 0.322 |", "| 3.2×10⁻¹⁴ | 0.332 |"),
            ("r_c of excited 2 row 11, 3.1e-11 -> 3.2e-11", "| 9.6×10⁻¹² | 3.1×10⁻¹¹ | 0.213 |", "| 9.6×10⁻¹² | 3.2×10⁻¹¹ | 0.213 |"),
            ("the smallest column of excited 2, 0.213 -> 0.313", "| 0.213 | `scan2_exc2_h1e-9.txt` |", "| 0.313 | `scan2_exc2_h1e-9.txt` |"),
            ("a log name: c1_exc2_h12_nov.log -> c1_exc2_h11_nov.log", "`c1_exc2_h12_nov.log`", "`c1_exc2_h11_nov.log`"),
        ]
        for what, old, new in muts:
            assert doc.count(old) == 1, (what, doc.count(old))
            try:
                b = report(run(doc.replace(old, new)))
                state = "caught" if b else "NOT CAUGHT"
            except (AssertionError, FileNotFoundError, StopIteration, IndexError, KeyError) as e:
                state = "caught (" + type(e).__name__ + ")"
            print(f"selftest: {what}: {state}")
            if state == "NOT CAUGHT":
                rc = 1
    sys.exit(rc)
