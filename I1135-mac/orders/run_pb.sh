#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
PY=/Users/nathan/venv-314/bin/python
O=scratch1135/orders
for s in zr zs; do
  $PY scratch1135/darboux/perbreak.py $s $O/MustFail1135$s.log > $O/perbreak_$s.log 2>&1
  echo "perbreak_$s exit $?"
done
# control inputs: one break's error line removed from each log
$PY - <<'PY'
import re
O = "scratch1135/orders"
for s, brk in (("zr", "wrong_coeffS2"), ("zs", "wrong_lowest")):
    src = open("review/MustFail1135%s.lean" % s, encoding="utf-8").read().split("\n")
    i0 = next(i for i, l in enumerate(src) if l.startswith("theorem %s " % brk) or l == "theorem %s" % brk or l.startswith("theorem %s\n" % brk))
    j = i0
    while j > 0 and not src[j].startswith(("/--", "set_option")):
        j -= 1
    k = i0 + 1
    while k < len(src) and not src[k].startswith(("/--", "set_option", "end ", "theorem ")):
        k += 1
    lo, hi = j + 1, k
    log = open("%s/MustFail1135%s.log" % (O, s), encoding="utf-8").read().split("\n")
    out, dropped = [], 0
    pat = re.compile(r"review/MustFail1135%s.lean:(\d+):\d+: error" % s)
    skip = False
    for l in log:
        m = pat.match(l)
        if m:
            skip = lo <= int(m.group(1)) <= hi
            dropped += skip
        elif re.match(r"review/", l):
            skip = False
        if not skip:
            out.append(l)
    assert dropped >= 1, (s, brk, lo, hi)
    open("%s/MustFail1135%s_drop.log" % (O, s), "w", encoding="utf-8").write("\n".join(out))
    print(s, brk, "lines", lo, hi, "dropped", dropped)
PY
for s in zr zs; do
  $PY scratch1135/darboux/perbreak.py $s $O/MustFail1135${s}_drop.log > $O/perbreak_${s}_drop.log 2>&1
  echo "perbreak_${s}_drop exit $?"
done
exit
}
