#!/bin/bash
# The head's review runs against `import DSS`: build, the axioms file and its sorryAx control, the five MustFail files,
# the per-break check, its dropped-break controls and its statement-error control.
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
export LEAN_NUM_THREADS=2
PY=/Users/nathan/venv-314/bin/python
B=scratch1135/head/final
date -u '+%Y-%m-%d %H:%M start'
git rev-parse HEAD
nice -n 10 lake build DSS > $B/build.log 2>&1
echo "build exit $?"
for f in Axioms1135zv MustFail1135zv MustFail1135zw MustFail1135zx MustFail1135zy MustFail1135zz; do
  t0=$(date +%s)
  nice -n 10 lake env lean review/$f.lean > $B/$f.log 2>&1
  e=$?
  t1=$(date +%s)
  echo "$f exit $e $((t1 - t0)) s errors $(grep -c ': error' $B/$f.log) $(date -u '+%Y-%m-%d %H:%M')"
done
$PY $B/axcheck.py review/Axioms1135zv.lean $B/Axioms1135zv.log > $B/axcheck.log 2>&1
echo "axcheck exit $?"
# control input: sorryAx planted in the line of head_plus_le
sed "s/^'DSS.Route3HeadBound.head_plus_le' depends on axioms: \[/&sorryAx, /" $B/Axioms1135zv.log \
  > $B/Axioms1135zv_ctl.log
echo "planted lines $(grep -c sorryAx $B/Axioms1135zv_ctl.log)"
$PY $B/axcheck.py review/Axioms1135zv.lean $B/Axioms1135zv_ctl.log > $B/axcheck_ctl.log 2>&1
echo "axcheck_ctl exit $?"
for s in zv zw zx zy zz; do
  $PY $B/perbreak_zv.py $s $B/MustFail1135$s.log > $B/perbreak_$s.log 2>&1
  echo "perbreak_$s exit $?"
done
# control inputs: one break's error lines dropped from each log (_drop), and one break's error lines moved into its
# statement (_stmt)
$PY - <<'PY'
import re
B = "scratch1135/head/final"
def span(s, brk):
    src = open("review/MustFail1135%s.lean" % s, encoding="utf-8").read().split("\n")
    i0 = next(i for i, l in enumerate(src) if re.match(r"theorem %s\b" % re.escape(brk), l))
    j = i0
    while j > 0 and not src[j].startswith(("/--", "set_option")):
        j -= 1
    k = i0 + 1
    while k < len(src) and not src[k].startswith(("/--", "set_option", "end ", "theorem ")):
        k += 1
    return i0 + 1, j + 1, k
def rewrite(s, brk, mode):
    t, lo, hi = span(s, brk)
    log = open("%s/MustFail1135%s.log" % (B, s), encoding="utf-8").read().split("\n")
    out, hit, skip = [], 0, False
    pat = re.compile(r"(review/MustFail1135%s.lean):(\d+):(\d+)(: error.*)" % s)
    for l in log:
        m = pat.match(l)
        if m:
            skip = lo <= int(m.group(2)) <= hi
            hit += skip
            if skip and mode == "stmt":
                l, skip = "%s:%d:10%s" % (m.group(1), t, m.group(4)), False
        elif re.match(r"review/", l):
            skip = False
        if not (skip and mode == "drop"):
            out.append(l)
    assert hit >= 1, (s, brk, lo, hi)
    open("%s/MustFail1135%s_%s.log" % (B, s, mode), "w", encoding="utf-8").write("\n".join(out))
    print(s, brk, mode, "lines", lo, hi, "errors", hit)
for s, brk in (("zv", "wrong_P_pos"), ("zw", "LMem.wrong_mono"), ("zx", "wrong_adm_iff"), ("zy", "wrong_dR_eq"),
               ("zz", "wrong_two_le_L")):
    rewrite(s, brk, "drop")
rewrite("zy", "wrong_sum_adm_eq", "stmt")
PY
for s in zv zw zx zy zz; do
  $PY $B/perbreak_zv.py $s $B/MustFail1135${s}_drop.log > $B/perbreak_${s}_drop.log 2>&1
  echo "perbreak_${s}_drop exit $?"
done
$PY $B/perbreak_zv.py zy $B/MustFail1135zy_stmt.log > $B/perbreak_zy_stmt.log 2>&1
echo "perbreak_zy_stmt exit $?"
date -u '+%Y-%m-%d %H:%M done'
exit
}
