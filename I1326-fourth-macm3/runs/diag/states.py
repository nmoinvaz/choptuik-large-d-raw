# states.py A.rts B.rts ... : largest and typical difference of the states' values (first part of each line)
import struct
import sys


def read(path):
    lines = open(path).read().split("\n")
    head = {}
    for i, t in enumerate(lines):
        k = t.split()
        if k and k[0] == "n":
            n = int(k[1])
            z = [struct.unpack(">d", bytes.fromhex(x.split()[0].rjust(16, "0")))[0] for x in lines[i + 1:i + 1 + n]]
            return head, z
        if k:
            head[k[0]] = k[1:]


s = {p: read(p) for p in sys.argv[1:]}
names = list(s)
print({p: (s[p][0].get("D", [""])[:1], s[p][0].get("parts"), len(s[p][1])) for p in names})
for a, b in zip(names, names[1:]):
    d = sorted((abs(x - y) for x, y in zip(s[a][1], s[b][1])), reverse=True)
    big = max(abs(x) for x in s[a][1])
    print(f"{a} - {b}: largest {d[0]:.2e}, 100th {d[99]:.2e}, median {d[len(d) // 2]:.2e}; largest value {big:.2e}")
