"""Position-based parsing of the head modules for the #1135 review files: every theorem block with its qualified
name (from the namespace stack at its position), and the skeleton lines (namespace, open, section, variable,
noncomputable section, end) in order. Run from lean/."""
import re

STOP = re.compile(r"\n(?=\n|theorem |lemma |def |abbrev |noncomputable |local |/--|/-!|set_option |end |@\[|open "
                  r"|section |variable |namespace )")
THM = re.compile(r"^(?:@\[simp\] )?(theorem|lemma) (\S+)", re.M)
SKEL = re.compile(r"^(namespace \S+|open .*|section\b.*|noncomputable section|variable .*|end\b.*)$", re.M)
MODS = ["Route3Ball", "Route3HeadKernel", "Route3HeadB7", "Route3HeadBound", "Route3HeadChecks"]


def parse(mod):
    """Theorem blocks [(start, end, kind, name, qualified)] and skeleton lines [(pos, text)] of DSS/<mod>.lean."""
    src = open("DSS/%s.lean" % mod, encoding="utf-8").read()
    skel = [(m.start(), m.group(1)) for m in SKEL.finditer(src)]
    thms = []
    for m in THM.finditer(src):
        stack = []
        for pos, line in skel:
            if pos > m.start():
                break
            if line.startswith("namespace "):
                stack.append(line.split()[1])
            elif line.startswith("section") or line == "noncomputable section":
                stack.append("")
            elif line.startswith("end"):
                stack.pop()
        e = STOP.search(src, m.start() + 1)
        thms.append((m.start(), e.start(), m.group(1), m.group(2), ".".join([s for s in stack if s] + [m.group(2)])))
    return src, thms, skel


def split(b):
    depth = 0
    for k, ch in enumerate(b):
        depth += ch in "([{⟨" and 1 or ch in ")]}⟩" and -1 or 0
        if depth == 0 and (b.startswith(" :=", k) or b.startswith("\n  |", k)):
            return b[:k], b[k:]
    raise ValueError(b)


if __name__ == "__main__":
    import sys
    for mod in sys.argv[1:] or MODS:
        src, thms, skel = parse(mod)
        print("=====", mod, len(thms))
        for s, e, kind, name, q in thms:
            print("--", q)
            print(split(src[s:e])[0])
