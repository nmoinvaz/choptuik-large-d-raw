"""Controls for the review-log checkers (#1135, route3d). Run from lean/:
python3 scratch1135/route3d/mk_controls.py
Writes ax_zk_mut.log (one theorem's axioms with sorryAx added) and mf_zo_drop.log (mf_zo.log without the error lines of
the first break of MustFail1135zo); axcheck.py and perbreak.py must each exit 1 on them."""
import re
D = "scratch1135/route3d/"
ax = open(D + "ax_zk.log", encoding="utf-8").read()
old = "'DSS.Route3SupG.norm_id' depends on axioms: [propext, Classical.choice, Quot.sound]"
assert ax.count(old) == 1
open(D + "ax_zk_mut.log", "w", encoding="utf-8").write(
    ax.replace(old, "'DSS.Route3SupG.norm_id' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]"))
lines = open("review/MustFail1135zo.lean", encoding="utf-8").read().split("\n")
idx = [i for i, l in enumerate(lines) if l.startswith("theorem wrong_")]
first, second = idx[0], idx[1]
name = re.match(r"theorem (\S+)", lines[first]).group(1)
j = second
while j > 0 and not lines[j].startswith(("/--", "set_option")):
    j -= 1
lo, hi = 1, j  # 1-based lines of the first break: up to the second break's docstring
log = open(D + "mf_zo.log", encoding="utf-8").read().split("\n")
keep, drop, skip = [], 0, False
for l in log:
    m = re.match(r"review/MustFail1135zo.lean:(\d+):\d+: error", l)
    if m:
        skip = int(m.group(1)) <= hi
        drop += skip
    elif re.match(r"review/MustFail1135zo.lean:\d+:\d+: ", l) or l.startswith(("real", "user", "sys")):
        skip = False
    if not skip:
        keep.append(l)
open(D + "mf_zo_drop.log", "w", encoding="utf-8").write("\n".join(keep))
print("dropped", drop, "error lines of", name, "(lines up to", hi, ")")
