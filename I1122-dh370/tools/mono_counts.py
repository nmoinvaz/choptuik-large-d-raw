#!/usr/bin/env python3
"""Counts of the monomorphized items of one hp build, from rustc's `-Z print-mono-items=y` output (#1122).

    python3 mono_counts.py build.stdout[.gz] [--top 40] [--md OUT.md] [--json OUT.json]

One line is `MONO_ITEM fn <signature> @@ cgu[Linkage] cgu[Linkage] ...`: an item is placed once in each codegen unit
listed (an `inline` function is copied into every unit that calls it; an `inline(always)` one is then dropped after LLVM
inlines it). `items` counts lines, `copies` counts the placements, which is what LLVM sees.
Groups: the crate of the item's own path (multidouble, multishoot, model, form_s, std, rayon, ...), the multidouble
function with its generic arguments removed, and the multidouble element types in its signature (the precision).
"""
import collections
import gzip
import json
import re
import sys


def strip_generics(s):
    """s without its generic argument lists (balanced <...>; `->` is not a bracket); a leading <T as Trait> header
    becomes `T as Trait`"""
    out, depth, i = [], 0, 0
    while i < len(s):
        c = s[i]
        if c == "<":
            depth += 1
        elif c == ">" and not (i > 0 and s[i - 1] == "-"):
            depth = max(depth - 1, 0)
        elif depth == 0:
            out.append(c)
        i += 1
    return "".join(out)


def own_path(sig):
    """the item's own path without generics: for `<T as Trait>::f::<..>` it is T's path (without generics) then ::f"""
    if sig.startswith("<"):
        d, i = 0, 0
        while i < len(sig):
            if sig[i] == "<":
                d += 1
            elif sig[i] == ">" and sig[i - 1] != "-":
                d -= 1
                if d == 0:
                    break
            i += 1
        head, rest = sig[1:i], sig[i + 1:]
        ty = head.split(" as ")[0] if " as " in head else head
        return strip_generics(ty) + (" as " + strip_generics(head.split(" as ", 1)[1]) if " as " in head else "") + strip_generics(rest)
    return strip_generics(sig)


TYPES = re.compile(r"multidouble::(?:[a-z_0-9]+::)*([A-Z][A-Za-z0-9]*)")
BACKEND = re.compile(r"backend::(Avx512|Avx2|Neon|Portable|Plain)\w*")


def main(argv):
    path = argv[0]
    top = int(argv[argv.index("--top") + 1]) if "--top" in argv else 40
    op = gzip.open if path.endswith(".gz") else open
    items = copies = 0
    by_crate = collections.Counter()
    by_crate_c = collections.Counter()
    by_fn = collections.Counter()
    by_fn_c = collections.Counter()
    by_type = collections.Counter()
    by_type_c = collections.Counter()
    by_backend_c = collections.Counter()
    fn_types = collections.defaultdict(collections.Counter)
    with op(path, "rt", errors="replace") as fh:
        for line in fh:
            if not line.startswith("MONO_ITEM "):
                continue
            body = line[len("MONO_ITEM "):].rstrip("\n")
            kind, _, rest = body.partition(" ")
            sig, _, cgus = rest.rpartition(" @@ ")
            n = len(re.findall(r"cgu\.\d+\[", cgus))
            items += 1
            copies += n
            p = own_path(sig)
            root = re.match(r"[<{]?([A-Za-z_0-9]+)", p)
            root = root.group(1) if root else "?"
            by_crate[root] += 1
            by_crate_c[root] += n
            if "multidouble::" in p:
                fn = p
                by_fn[fn] += 1
                by_fn_c[fn] += n
            tys = set(TYPES.findall(sig))
            for t in tys:
                by_type[t] += 1
                by_type_c[t] += n
                if "multidouble::" in p:
                    fn_types[p][t] += 1
            for b in set(m.group(1) for m in BACKEND.finditer(sig)):
                by_backend_c[b] += n
    md_items = sum(by_fn.values())
    md_copies = sum(by_fn_c.values())
    res = dict(file=path, items=items, copies=copies, multidouble_own_items=md_items, multidouble_own_copies=md_copies,
               by_crate=dict(by_crate.most_common(12)), by_crate_copies=dict(by_crate_c.most_common(12)),
               by_type_items=dict(by_type.most_common(25)), by_type_copies=dict(by_type_c.most_common(25)),
               by_backend_copies=dict(by_backend_c),
               top_fn=[(f, by_fn[f], by_fn_c[f], dict(fn_types[f].most_common(4))) for f, _ in by_fn_c.most_common(top)])
    if "--json" in argv:
        json.dump(res, open(argv[argv.index("--json") + 1], "w"), indent=1)
    lines = [f"mono items in {path}: {items} items, {copies} copies; multidouble's own functions: {md_items} items, "
             f"{md_copies} copies", ""]
    lines += ["| crate of the item's path | items | copies |", "|---|---:|---:|"]
    lines += [f"| {c} | {by_crate[c]} | {by_crate_c[c]} |" for c, _ in by_crate_c.most_common(10)]
    lines += ["", "| multidouble type in the signature | items | copies |", "|---|---:|---:|"]
    lines += [f"| {t} | {by_type[t]} | {by_type_c[t]} |" for t, _ in by_type_c.most_common(20)]
    lines += ["", "| backend in the signature | copies |", "|---|---:|"]
    lines += [f"| {b} | {c} |" for b, c in by_backend_c.most_common()]
    lines += ["", f"| multidouble function (generics removed), top {top} by copies | items | copies | types (items) |",
              "|---|---:|---:|---|"]
    for f, ni, nc, ty in res["top_fn"]:
        lines.append(f"| `{f[:110]}` | {ni} | {nc} | {', '.join(f'{k} {v}' for k, v in ty.items())} |")
    txt = "\n".join(lines)
    if "--md" in argv:
        open(argv[argv.index("--md") + 1], "w").write(txt + "\n")
    print(txt)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
