"""python3 cmp_with_b5_mutations_log.py STEP5_RAW_DIR b5_mutations.log: rebuild b5_mutations.log's blocks from the step logs of the
twelve b5_mut_* steps (first line, the command, replaced by '== python3 <args>', and '   exit <rc>' from exits.tsv) and diff them
with the stored file, ignoring run times (N s) and [N s]."""
import difflib, os, re, sys

raw, stored = sys.argv[1], sys.argv[2]
rc = {l.split("\t")[0]: l.split("\t")[1] for l in open(os.path.join(raw, "exits.tsv")).read().splitlines()[1:]}
blocks = []
for sid in sorted((i for i in rc if i.startswith("b5_mut_")), key=lambda i: i):
    lines = open(os.path.join(raw, "step_logs", sid + ".log")).read().splitlines()
    args = lines[0].split(" python3 ", 1)[0] if False else re.sub(r"^.*?(b5_\w+\.py)", r"python3 \1", lines[0])
    blocks.append((args, ["== " + args] + lines[1:] + ["   exit " + rc[sid]]))
st = open(stored).read().splitlines()
norm = lambda ls: [re.sub(r" +[(\[]\d+ s[)\]]", "", l) for l in ls]
mine = {b[0]: norm(b[1]) for b in blocks}
bad = 0
cur, got = None, {}
for l in st:
    if l.startswith("== "):
        cur = l[3:]
        got[cur] = []
    got[cur].append(l)
for k in got:
    a, b = norm(got[k]), mine.get(k)
    if b is None:
        print("MISSING step for", k)
        bad += 1
    elif a != b:
        bad += 1
        print("DIFF", k)
        print("\n".join(list(difflib.unified_diff(a, b, "stored", "step", lineterm="", n=0))[:12]))
print(f"{len(got)} stored blocks, {len(mine)} step logs, {bad} differ")
sys.exit(1 if bad else 0)
