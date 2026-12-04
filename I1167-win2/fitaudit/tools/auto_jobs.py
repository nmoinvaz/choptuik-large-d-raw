"""auto_jobs.py: candidate commands for the scripts not yet run, from the notes and the scripts' own usage blocks, without placeholders."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = "D:/choptuik-i1167"
rank = json.load(open(os.path.join(ROOT, "rank.json")))
cmds = json.load(open(os.path.join(ROOT, "cmds.json")))
done = set()
for fn in ("B1.tsv", "B2.tsv"):
    if os.path.exists(os.path.join(ROOT, fn)):
        for l in open(os.path.join(ROOT, fn), encoding="utf-8"):
            done.add(l.split("\t")[3].split()[0].split("/")[-1])
ph = re.compile(r"[A-Z]{3,}|<|>|\$|…|\.\.\.|\[|\]|\{|\}|\|")
jobs = []
skipped = []
for f, n, lines, nums, where in rank:
    b = os.path.basename(f)
    if b in done:
        continue
    cand = []
    c = cmds.get(f, {})
    for rel, ln, cmd in c.get("found", []):
        cand.append(cmd)
    if c.get("doc"):
        m = re.search(r"python3?(?:\.exe)?\s+(?:-u\s+)?(?:[\w./-]*/)?(" + re.escape(b) + r".*)$", c["doc"])
        if m:
            cand.append(m.group(1))
    pick = None
    for cmd in cand:
        cmd = re.split(r"\s*(?:\\$|>|&&|;|2>&1|#)", cmd)[0].strip()
        if not cmd.startswith(b):
            continue
        rest = cmd[len(b):]
        if ph.search(rest) or "--mutate" in rest:
            continue
        pick = cmd
        break
    if pick is None:
        txt = open(os.path.join(REPO, f), encoding="utf-8", errors="replace").read()
        if '"--selftest"' in txt or "'--selftest'" in txt or "--selftest" in txt[:6000]:
            pick = b + " --selftest"
        elif re.search(r"\bselftest\b", txt[:6000]):
            pick = b + " selftest"
    if pick is None:
        skipped.append((f, nums))
        continue
    d = os.path.dirname(f) or "."
    jobs.append((b[:-3] + "_auto", 5, d, pick, nums))
print(len(jobs), "candidate jobs;", len(skipped), "scripts without a placeholder-free command")
with open(os.path.join(ROOT, "B3.tsv"), "w", encoding="utf-8", newline="\n") as fh:
    for j in jobs:
        fh.write("\t".join(str(x) for x in j[:4]) + "\n")
for j in jobs[:80]:
    print(f"{j[0]:34s} {j[2]:28s} {j[3][:100]}")
open(os.path.join(ROOT, "skipped_noncmd.txt"), "w").write("\n".join(f"{f}\t{n}" for f, n in skipped))
