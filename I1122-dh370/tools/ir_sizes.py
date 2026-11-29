#!/usr/bin/env python3
"""IR line count per `define` of one build's LLVM IR (#1122): how big the callers get after forced inlining.

    python3 ir_sizes.py OUT.json FILE.ll [FILE.ll ...] [--top 20]
    python3 ir_sizes.py --compare BASE.json OTHER.json [--md OUT.md] [--top 20]

First form: streams each .ll file, counts the lines of every `define` (its header line to the closing `}`), demangles
the legacy `_ZN...E` name (its hash dropped) and writes the totals, the 200 largest defines and the lines summed per
demangled path. Legacy mangling puts the generic arguments in the hash only, so two instances of one generic function
share a path: the per-path sums are what two builds can be matched on (their hashes differ with the multidouble
revision). Second form: the 20 largest defines of each build and the paths with the most lines, side by side.
"""
import collections
import json
import re
import sys

DEF = re.compile(r"^define\b[^@]*@(\"[^\"]+\"|[^\s(]+)")


def demangle(name):
    name = name.strip('"')
    if not (name.startswith("_ZN") and name.endswith("E")):
        return name
    i, parts = 3, []
    while i < len(name) - 1:
        j = i
        while j < len(name) and name[j].isdigit():
            j += 1
        if j == i:
            break
        n = int(name[i:j])
        parts.append(name[j:j + n])
        i = j + n
    if parts and re.fullmatch(r"h[0-9a-f]{16}", parts[-1]):
        parts.pop()
    out = []
    for p in parts:
        if p.startswith("_$"):
            p = p[1:]
        p = (p.replace("$LT$", "<").replace("$GT$", ">").replace("$C$", ",").replace("$u20$", " ")
             .replace("$RF$", "&").replace("$LP$", "(").replace("$RP$", ")").replace("$BP$", "*")
             .replace("$u5b$", "[").replace("$u5d$", "]").replace("$u7b$", "{").replace("$u7d$", "}")
             .replace("..", "::"))
        out.append(p)
    return "::".join(out)


def scan(files):
    defs, total_lines = [], 0
    for f in files:
        cur = None
        with open(f, "r", errors="replace") as fh:
            for line in fh:
                total_lines += 1
                if cur is None:
                    if line.startswith("define "):
                        m = DEF.match(line)
                        cur = [m.group(1) if m else "?", 1]
                else:
                    cur[1] += 1
                    if line.startswith("}"):
                        defs.append((demangle(cur[0]), cur[1]))
                        cur = None
    return defs, total_lines


def summarize(files, top):
    defs, total = scan(files)
    by_path = collections.Counter()
    count_path = collections.Counter()
    for p, n in defs:
        by_path[p] += n
        count_path[p] += 1
    defs.sort(key=lambda d: -d[1])
    sizes = sorted(n for _, n in defs)
    q = lambda f: sizes[min(len(sizes) - 1, int(f * len(sizes)))] if sizes else 0
    return dict(files=[f.rsplit("/", 1)[-1] for f in files], total_lines=total, defines=len(defs),
                define_lines=sum(sizes), p50=q(0.5), p99=q(0.99), p999=q(0.999), max=sizes[-1] if sizes else 0,
                top_defines=defs[:200], top_paths=[(p, by_path[p], count_path[p]) for p, _ in by_path.most_common(200)])


def compare(a, b, top, md):
    A, B = json.load(open(a)), json.load(open(b))
    L = ["| | " + a.rsplit("/", 1)[-1] + " | " + b.rsplit("/", 1)[-1] + " | ratio |", "|---|---:|---:|---:|"]
    for k in ("total_lines", "defines", "define_lines", "p50", "p99", "p999", "max"):
        L.append(f"| {k} | {A[k]} | {B[k]} | {B[k] / A[k]:.3f} |" if A[k] else f"| {k} | {A[k]} | {B[k]} | |")
    L += ["", f"The {top} largest defines of each build (lines; path without hash)", "",
          "| # | base lines | base path | other lines | other path |", "|--:|--:|---|--:|---|"]
    for i in range(min(top, len(A["top_defines"]), len(B["top_defines"]))):
        x, y = A["top_defines"][i], B["top_defines"][i]
        L.append(f"| {i + 1} | {x[1]} | `{x[0][:90]}` | {y[1]} | `{y[0][:90]}` |")
    pa = {p: (n, c) for p, n, c in A["top_paths"]}
    pb = {p: (n, c) for p, n, c in B["top_paths"]}
    L += ["", f"The {top} paths with the most lines in the base build (summed over their instances)", "",
          "| path | base lines (defines) | other lines (defines) | ratio |", "|---|--:|--:|--:|"]
    for p, n, c in A["top_paths"][:top]:
        o = pb.get(p)
        L.append(f"| `{p[:90]}` | {n} ({c}) | {o[0] if o else 'n/a'} ({o[1] if o else 0}) | "
                 f"{(o[0] / n if o else 0):.2f} |")
    txt = "\n".join(L)
    if md:
        open(md, "w").write(txt + "\n")
    print(txt)


def main(argv):
    top = int(argv[argv.index("--top") + 1]) if "--top" in argv else 20
    if argv[0] == "--compare":
        md = argv[argv.index("--md") + 1] if "--md" in argv else None
        compare(argv[1], argv[2], top, md)
        return 0
    out, files = argv[0], [a for a in argv[1:] if a.endswith(".ll")]
    if not files:
        raise SystemExit("no .ll files given")
    r = summarize(files, top)
    json.dump(r, open(out, "w"), indent=1)
    print(f"{len(files)} files, {r['total_lines']} lines, {r['defines']} defines, max {r['max']}, p99.9 {r['p999']}")
    for p, n in r["top_defines"][:top]:
        print(f"{n:9d}  {p[:120]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
