"""final.py: fitaudit_table.tsv and fitaudit_table.md from report.json and manual.json (run report.py first)."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(os.path.join(ROOT, "report.json")))
manual = json.load(open(os.path.join(ROOT, "manual.json")))


def reason(r):
    w = r.get("why", "")
    ex = r.get("exit")
    if r["status"] == "not run":
        return "no command found"
    if "numba" in w:
        return "needs numba"
    if "ecc" in w.lower() and "No such file" in w:
        return "needs the external Ecker et al. data (../ecc), not in the repository"
    if "modecount_cx" in w:
        return "needs an hpkernel build with modecount_cx.CSolver (the installed 0.1.0 lacks it)"
    if "No such file" in w or "FileNotFound" in w:
        return "needs input files that the repository or the raw clone here does not hold: " + w[:70]
    if "required" in w or "IndexError" in w or "expected one argument" in w or "usage" in w.lower():
        return "needs arguments or a state that no note gives without placeholders"
    if "not in a task folder" in w:
        return "refuses to write outside the raw repository (ran with --allow_unraw: no audited call)"
    if ex == 0:
        return "ran, exit 0: no numpy lstsq, solve or polyfit call executed on that path (mpmath, scipy, SVD or own routine, or a branch the command does not reach)"
    return f"exit {ex}: {w[:80]}"


out = []
for i, r in enumerate(rows, 1):
    b = os.path.basename(r["script"])
    m = manual.get(b)
    v = dict(rank=i, script=r["script"], numbers=r["nums"], quoted_in=r["quoted_in"], status=r["status"], command=r.get("cmd", ""), exit=r.get("exit", ""))
    if r["status"] == "measured":
        sw = r.get("swap")
        v.update(calls=r["calls"], sites=r["sites"], cond=r["cond"], noise=r["noise"], err=r["err"], at=r["at"])
        if sw is None:
            v["swap"] = "not run"
        elif sw["agree"] is None:
            v["swap"] = "printed numbers identical"
        else:
            v["swap"] = f"{sw['lines']} lines change, first at digit {sw['agree']:.1f}: {sw['ex'][:80]}"
        if m:
            v.update(verdict=m["verdict"], basis=m["basis"], digits=m["digits"], note=m["moves"])
        else:
            if sw is not None:
                if sw["agree"] is None or sw["agree"] >= 8:
                    vd, basis = "OK", "swap"
                else:
                    vd, basis = "WATCH", "swap: printed numbers move at digit %.1f, not reviewed against the notes" % sw["agree"]
            elif r["noise"] < 1e-10:
                vd, basis = "OK", "bound"
            elif r["err"] < 1e-10:
                vd, basis = "OK", "measured (the bound %.0e is pessimistic)" % r["noise"]
            else:
                vd, basis = "WATCH", "measured error %.0e, no swap run" % r["err"]
            v.update(verdict=vd, basis=basis, digits="not determined" if r["nums"] else "not quoted", note="")
    else:
        v.update(calls=0, verdict="not measured", basis="", digits="", note=reason(r))
    out.append(v)
json.dump(out, open(os.path.join(ROOT, "final.json"), "w"), indent=0)
cols = ["rank", "script", "numbers", "quoted_in", "status", "command", "exit", "calls", "sites", "cond", "noise", "err", "at", "swap", "digits", "verdict", "basis", "note"]
with open(os.path.join(ROOT, "fitaudit_table.tsv"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\t".join(["#", "script", "numbers_quoted(proxy)", "quoted_in", "status", "command", "exit", "calls", "sites", "worst_cond", "cond_x_2^-53", "worst_float64_error", "at_worst_cond",
                        "swap_run", "quoted_digits", "verdict", "basis", "what_moves_or_why_not"]) + "\n")
    for v in out:
        fh.write("\t".join("" if v.get(c) is None else (f"{v[c]:.2e}" if isinstance(v.get(c), float) else str(v.get(c, ""))).replace("\t", " ").replace("\n", " ") for c in cols) + "\n")
import collections
c = collections.Counter(v["verdict"] for v in out)
print(dict(c))
st = collections.Counter((v["status"], v["verdict"]) for v in out)
print(dict(st))
