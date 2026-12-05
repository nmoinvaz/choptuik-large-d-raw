"""mkruns4.py: runs4 = a copy of the run dir runs3 with the four planted_kK_ring runs replaced by the ring stage run with its stored work removed
(ring/run/kK/ring.{json,log,out}); the specs.txt lines keep their names. NAME.out loses the 'exit N seconds S' footer, which becomes NAME.exit and NAME.time"""
import os, re, shutil, sys
src, ring, dst = sys.argv[1:4]
shutil.copytree(src, dst)
for K in (19, 20, 21, 22):
    n = f"planted_k{K}_ring"
    out = open(f"{ring}/k{K}/ring.out", encoding="utf-8").read().rstrip("\n").split("\n")
    m = re.fullmatch(r"exit (\d+) seconds (\d+)", out[-1])
    assert m, out[-1]
    open(f"{dst}/{n}.out", "w", encoding="utf-8", newline="").write("\n".join(out[:-1]) + "\n")
    open(f"{dst}/{n}.exit", "w").write(m.group(1))
    open(f"{dst}/{n}.time", "w").write(m.group(2))
    open(f"{dst}/{n}.err", "w").write("")
    shutil.copy(f"{ring}/k{K}/ring.json", f"{dst}/{n}.json")
    shutil.copy(f"{ring}/k{K}/ring.log", f"{dst}/{n}.log")
    print(n, m.group(1), m.group(2))
