#!/usr/bin/env python3
"""moves.py RUNDIR STORED_PROOF NOTES_ROOT [OUT_MD]: what moves when the stored files are replaced by the regenerated ones.

RUNDIR       a run of units_w.py (its results/ and new/)
STORED_PROOF solver/proof of the branch, with the stored files (the old ones)
NOTES_ROOT   the repository root: the notes under proof/ and notes/ are searched for quoted numbers of a changed file; README.md and
             the papers are searched too and only listed (they are not edited by this task)

For each of the 34 files: status of the new file against the stored one (the audit's compare), the flags that carry a verdict
(boolean and ok/pass/verdict-named leaves of a JSON; the lines of a log that carry `ok`, `pass`, `fail`, `certif`, `exit`, `midpoint`
with their numbers masked) and whether they are unchanged, and the numbers quoted near the file's name in a note that appear in the
stored file and no longer in the new one (rounded to the digits quoted)."""
import glob
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audit_run_win as A  # noqa: E402

RUN, STORED, ROOT = sys.argv[1], sys.argv[2], sys.argv[3]
OUTMD = sys.argv[4] if len(sys.argv) > 4 else os.path.join(RUN, "moves.md")
spec = importlib.util.spec_from_file_location("units_w", os.path.join(HERE, "units_w.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

NUM = re.compile(r"[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?")
VWORDS = re.compile(r"\b(ok|pass(es|ed)?|fail(s|ed)?|certif\w*|exit|midpoint|MISMATCH|OK|True|False|underflow|RuntimeError|Traceback)\b")
FLAGKEY = re.compile(r"(^|[_/])(ok|pass|passed|verdict|certified|success)($|[_/\[])", re.I)


def flags(path):
    if path.endswith(".json"):
        out = {}

        def walk(o, p):
            if isinstance(o, dict):
                for k, v in o.items():
                    walk(v, p + "/" + k)
            elif isinstance(o, list):
                for i, v in enumerate(o):
                    walk(v, f"{p}[{i}]")
            elif isinstance(o, bool) or (FLAGKEY.search(p) and isinstance(o, str)):
                out[p] = o
        walk(json.load(open(path, encoding="utf-8")), "")
        return out
    ls = open(path, encoding="utf-8", errors="replace").read().replace("\r\n", "\n").splitlines()
    return [NUM.sub("#", l.strip())[:160] for l in ls if VWORDS.search(l) and not l.startswith("  File")]


def verdict_same(a, b):
    if isinstance(a, dict):
        common = [k for k in a if k in b]
        diff = [k for k in common if a[k] != b[k]]
        return not diff, f"{len(common)} flags in both, {len(diff)} changed" + (f" (e.g. {diff[0]})" if diff else "") + (
            f"; {len(set(b) - set(a))} new, {len(set(a) - set(b))} gone" if set(a) ^ set(b) else "")
    # logs: the verdict-bearing lines in order, numbers masked; a prefix relation is reported
    if a == b:
        return True, f"{len(a)} verdict lines equal"
    kind = "stored is a prefix of the new" if b[:len(a)] == a else "differ"
    return False, f"{len(a)} stored, {len(b)} new verdict lines; {kind}"


def values(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    return [float(x) for x in NUM.findall(txt) if re.search(r"\d", x)]


def sig(s):
    d = re.sub(r"^[-+]?0*\.?0*", "", s.split("e")[0].split("E")[0].replace(".", "")).rstrip("0")
    return max(1, len(d))


def same_at(tok, vals):
    n = sig(tok)
    t = float(tok)
    return any(v == t or (v != 0 and t != 0 and f"{v:.{n - 1}e}" == f"{t:.{n - 1}e}") for v in vals)


rows, notes_hits = [], []
mds = [p for p in glob.glob(ROOT + "/proof/*.md") + glob.glob(ROOT + "/notes/*.md")] + [ROOT + "/README.md"] + glob.glob(ROOT + "/paper*/*.tex") + glob.glob(ROOT + "/*.tex")
for u in m.UNITS:
    res = json.load(open(os.path.join(RUN, "results", u["id"] + ".json")))
    for o in u["outs"]:
        name, stored = (o, o) if isinstance(o, str) else (o[0], o[1] if len(o) > 1 and o[1] else o[0])
        newp = os.path.join(RUN, "new", u["id"], name.replace("/", "__"))
        oldp = os.path.join(STORED, stored)
        r = res["files"][stored]
        row = {"file": stored, "status": r["status"], "detail": (f"{r.get('differ', '')}/{r.get('leaves', r.get('lines', ''))} max rel {r['max_rel']:.2g}" if r["status"] != "equal" and r.get("max_rel") is not None else "")}
        try:
            fa, fb = flags(oldp), flags(newp)
            row["verdict_same"], row["verdict_note"] = verdict_same(fa, fb)
        except Exception as e:  # noqa: BLE001
            row["verdict_same"], row["verdict_note"] = None, f"not checkable: {e}"
        rows.append(row)
        if r["status"] == "equal":
            continue
        base = os.path.basename(stored)
        ov, nv = values(oldp), values(newp)
        for nf in mds:
            if not os.path.exists(nf):
                continue
            ls = open(nf, encoding="utf-8", errors="replace").read().splitlines()
            for i, l in enumerate(ls):
                if base in l or base.rsplit(".", 1)[0] in l:
                    win = ls[max(0, i - 6): i + 7]
                    seen = set()
                    for j, w in enumerate(win):
                        for tok in NUM.findall(w):
                            if "e" in tok.lower() or "." in tok:
                                if tok in seen:
                                    continue
                                seen.add(tok)
                                if len(tok.lstrip("+-0.")) >= 2 and same_at(tok, ov) and not same_at(tok, nv):
                                    notes_hits.append((os.path.relpath(nf, ROOT).replace(os.sep, "/"), max(0, i - 6) + j + 1, base, tok, w.strip()[:150]))
out = ["# what moves, by file", "", f"run: `{RUN}`; stored files: `{STORED}`", "",
       "| file | status | size | verdict flags/lines |", "|---|---|---|---|"]
for r in rows:
    vs = {True: "unchanged", False: "CHANGED", None: "-"}[r["verdict_same"]]
    out.append(f"| `{r['file']}` | {r['status']} | {r['detail']} | {vs}: {r['verdict_note']} |")
out += ["", "# quoted numbers that move (a number quoted within 6 lines of a changed file's name, present in the stored file at the digits",
        "# quoted and not in the new one): note, line, file, number, line text", ""]
seen = set()
for h in notes_hits:
    if h in seen:
        continue
    seen.add(h)
    out.append(f"{h[0]}:{h[1]}\t{h[2]}\t{h[3]}\t{h[4]}")
open(OUTMD, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("\n".join(out[:60]))
print(f"... {len(notes_hits)} candidate quoted numbers; written {OUTMD}")
