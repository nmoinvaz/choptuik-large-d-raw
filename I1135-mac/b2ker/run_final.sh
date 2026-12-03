#!/bin/bash
# Item 13's review runs against `import DSS`: build, the three review files, the axioms check and its control, the
# per-break check and its drop controls.
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
export LEAN_NUM_THREADS=2
PY=/Users/nathan/venv-314/bin/python
B=scratch1135/b2ker
date -u '+%Y-%m-%d %H:%M start'
git rev-parse HEAD
nice -n 10 lake build DSS > $B/build.log 2>&1
echo "build exit $?"
for f in Axioms1135zt MustFail1135zt MustFail1135zu; do
  t0=$(date +%s)
  nice -n 10 lake env lean review/$f.lean > $B/$f.log 2>&1
  e=$?
  t1=$(date +%s)
  echo "$f exit $e $((t1 - t0)) s $(date -u '+%Y-%m-%d %H:%M')"
done
$PY $B/axcheck.py review/Axioms1135zt.lean $B/Axioms1135zt.log > $B/axcheck.log 2>&1
echo "axcheck exit $?"
# control input: sorryAx planted in the line of eigenbasis_real
sed "s/^'DSS.FastEigenvaluesM.eigenbasis_real' depends on axioms: \[/&sorryAx, /" $B/Axioms1135zt.log \
  > $B/Axioms1135zt_ctl.log
echo "planted lines $(grep -c sorryAx $B/Axioms1135zt_ctl.log)"
$PY $B/axcheck.py review/Axioms1135zt.lean $B/Axioms1135zt_ctl.log > $B/axcheck_ctl.log 2>&1
echo "axcheck_ctl exit $?"
for s in zt zu; do
  $PY $B/perbreak.py $s $B/MustFail1135$s.log > $B/perbreak_$s.log 2>&1
  echo "perbreak_$s exit $?"
done
# control inputs: one break's error lines removed from each log
$PY - <<'PY'
import re
B = "scratch1135/b2ker"
for s, brk in (("zt", "wrong_eig_real"), ("zu", "wrong_ker_jacR")):
    src = open("review/MustFail1135%s.lean" % s, encoding="utf-8").read().split("\n")
    i0 = next(i for i, l in enumerate(src) if re.match(r"theorem %s\b" % brk, l))
    j = i0
    while j > 0 and not src[j].startswith(("/--", "set_option")):
        j -= 1
    k = i0 + 1
    while k < len(src) and not src[k].startswith(("/--", "set_option", "end ", "theorem ")):
        k += 1
    lo, hi = j + 1, k
    log = open("%s/MustFail1135%s.log" % (B, s), encoding="utf-8").read().split("\n")
    out, dropped, skip = [], 0, False
    pat = re.compile(r"review/MustFail1135%s.lean:(\d+):\d+: error" % s)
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
    open("%s/MustFail1135%s_drop.log" % (B, s), "w", encoding="utf-8").write("\n".join(out))
    print(s, brk, "lines", lo, hi, "dropped", dropped)
PY
for s in zt zu; do
  $PY $B/perbreak.py $s $B/MustFail1135${s}_drop.log > $B/perbreak_${s}_drop.log 2>&1
  echo "perbreak_${s}_drop exit $?"
done
date -u '+%Y-%m-%d %H:%M done'
exit
}
