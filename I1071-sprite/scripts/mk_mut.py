import sys
p, every = sys.argv[1], int(sys.argv[2])
out = []
i = 0
for line in open(p).read().split("\n"):
    toks = line.split(" ")
    for j, t in enumerate(toks):
        if t.strip():
            i += 1
            if i % every == 0:
                toks[j] = "QX%d" % i
    out.append(" ".join(toks))
open(p, "w").write("\n".join(out))
