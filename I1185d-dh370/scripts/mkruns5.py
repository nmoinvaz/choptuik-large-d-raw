"""mkruns5.py SRC STAGES DST: DST = a copy of the run dir SRC with the 11 stage runs that saw no calls (planted_k19_{plants,recomplete},
planted_k20..22_{plants,real,recomplete}) replaced by the stage runs with their stored work removed (STAGES/kK/STAGE.{json,log,out}, K 19 plants from
STAGES/pfull_k19/plants.*); the specs.txt lines keep their names. NAME.out loses the 'exit N seconds S' footer, which becomes NAME.exit and NAME.time"""
import os, re, shutil, sys
src, stages, dst = sys.argv[1:4]
shutil.copytree(src, dst)
todo = [(19, "plants", "pfull_k19"), (19, "recomplete", "k19")] + [(K, s, f"k{K}") for K in (20, 21, 22) for s in ("plants", "real", "recomplete")]
for K, st, d in todo:
    n = f"planted_k{K}_{st}"
    out = open(f"{stages}/{d}/{st}.out", encoding="utf-8").read().rstrip("\n").split("\n")
    m = re.fullmatch(r"exit (\d+) seconds (\d+)", out[-1])
    assert m, (n, out[-1])
    open(f"{dst}/{n}.out", "w", encoding="utf-8", newline="").write("\n".join(out[:-1]) + "\n")
    open(f"{dst}/{n}.exit", "w").write(m.group(1))
    open(f"{dst}/{n}.time", "w").write(m.group(2))
    open(f"{dst}/{n}.err", "w").write("")
    shutil.copy(f"{stages}/{d}/{st}.json", f"{dst}/{n}.json")
    shutil.copy(f"{stages}/{d}/{st}.log", f"{dst}/{n}.log")
    print(n, m.group(1), m.group(2))
