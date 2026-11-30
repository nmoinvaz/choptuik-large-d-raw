#!/usr/bin/env python3
"""Inventory of `#[inline(always)]` sites in a multidouble src tree: file, kind (fn | closure | doc), impl header, name.

    python3 sites.py SRC_DIR [--tsv OUT]
"""
import os, re, sys

ATTR = "#[inline(always)]"
FN = re.compile(r"\bfn\s+(\w+)")
IMPL = re.compile(r"^(?:unsafe\s+)?impl\b(.*?)(?:\s*(?:where\b.*)?\{\s*)?$")


def sites(root):
    out = []
    for dp, _, fs in os.walk(root):
        for f in sorted(fs):
            if not f.endswith(".rs"):
                continue
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, root)
            L = open(p).read().split("\n")
            impl = ""
            for i, s in enumerate(L):
                m = IMPL.match(s)
                if m and not s.startswith(" "):
                    impl = re.sub(r"\s+", " ", m.group(1).strip())
                elif re.match(r"^(pub )?(trait|struct|enum|mod|fn)\b", s) and not s.startswith(" "):
                    impl = ""
                if ATTR not in s:
                    continue
                t = s.strip()
                if t.startswith("//"):
                    out.append((rel, i + 1, "doc", impl, ""))
                    continue
                after = s.split(ATTR, 1)[1].strip()
                if after == "":  # attribute on its own line: the item follows
                    name, kind = "?", "fn"
                    for j in range(i + 1, min(i + 8, len(L))):
                        m = FN.search(L[j])
                        if m:
                            name = m.group(1)
                            break
                        if re.match(r"^\s*(\|\||move\s*\||\|)", L[j]):
                            kind = "closure"
                            break
                    out.append((rel, i + 1, kind, impl, name))
                else:
                    m = FN.search(after)
                    if m:
                        out.append((rel, i + 1, "fn", impl, m.group(1)))
                    elif re.match(r"(\|\||move\s*\||\|)", after):
                        out.append((rel, i + 1, "closure", impl, ""))
                    else:
                        out.append((rel, i + 1, "other", impl, after[:30]))
    return out


if __name__ == "__main__":
    S = sites(sys.argv[1] + "/src" if os.path.isdir(sys.argv[1] + "/src") else sys.argv[1])
    if "--tsv" in sys.argv:
        with open(sys.argv[sys.argv.index("--tsv") + 1], "w") as fh:
            for r in S:
                fh.write("\t".join(map(str, r)) + "\n")
    import collections
    c = collections.Counter((r[0], r[2]) for r in S)
    files = sorted({r[0] for r in S})
    print(f"{len(S)} sites")
    print(f"{'file':28s} {'fn':>5s} {'closure':>8s} {'doc':>4s} {'other':>6s}")
    for f in files:
        print(f"{f:28s} {c[(f,'fn')]:5d} {c[(f,'closure')]:8d} {c[(f,'doc')]:4d} {c[(f,'other')]:6d}")
