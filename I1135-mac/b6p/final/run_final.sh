#!/bin/bash
# Lemma B6′ in full (row 15), review runs against `import DSS`: build, the axioms file and its sorryAx control, the
# four MustFail files, the per-break check, its dropped-break controls and its statement-error control, then
# ci_review.py and check_numbers.py --selftest.
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
export LEAN_NUM_THREADS=2
PY=/Users/nathan/venv-314/bin/python
B=scratch1135/b6p/final
date -u '+%Y-%m-%d %H:%M start'
git rev-parse HEAD
nice -n 10 lake build DSS > $B/build.log 2>&1
echo "build exit $?"
run() {
  t0=$(date +%s)
  nice -n 10 lake env lean review/$1.lean > $B/$1.log 2>&1
  e=$?
  echo "$1 exit $e $(( $(date +%s) - t0 )) s errors $(grep -c ': error' $B/$1.log) $(date -u '+%Y-%m-%d %H:%M')"
}
run Axioms1135ba & run MustFail1135ba & wait
run MustFail1135bb & run MustFail1135bc & wait
run MustFail1135bd
$PY $B/axcheck.py review/Axioms1135ba.lean $B/Axioms1135ba.log > $B/axcheck.log 2>&1
echo "axcheck exit $?"
# control input: sorryAx planted in the line of lemmaB6P_full
sed "s/^'DSS.LemmaB6PSolve.lemmaB6P_full' depends on axioms: \[/&sorryAx, /" $B/Axioms1135ba.log > $B/Axioms1135ba_ctl.log
echo "planted lines $(grep -c sorryAx $B/Axioms1135ba_ctl.log)"
$PY $B/axcheck.py review/Axioms1135ba.lean $B/Axioms1135ba_ctl.log > $B/axcheck_ctl.log 2>&1
echo "axcheck_ctl exit $?"
for s in ba bb bc bd; do
  $PY $B/perbreak_zv.py $s $B/MustFail1135$s.log > $B/perbreak_$s.log 2>&1
  echo "perbreak_$s exit $?"
done
# control inputs: one break's error lines dropped from each log (_drop), and one break's error lines moved into its
# statement (_stmt)
$PY - <<'PY'
import re
B = "scratch1135/b6p/final"
def span(s, brk):
    src = open("review/MustFail1135%s.lean" % s, encoding="utf-8").read().split("\n")
    i0 = next(i for i, l in enumerate(src) if re.match(r"theorem %s\b" % re.escape(brk), l))
    j = i0
    while j > 0 and not src[j].startswith(("/--", "set_option")):
        j -= 1
    k = i0 + 1
    while k < len(src) and not src[k].startswith(("/--", "set_option", "end ", "theorem ", "omit ")):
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
rewrite("ba", "wrong_volterra", "drop")
rewrite("bb", "wrong_transport", "drop")
rewrite("bc", "wrong_hasDerivAt_pw", "drop")
rewrite("bd", "wrong_lemmaB6P_full", "drop")
rewrite("bd", "wrong_lemmaB6P_full", "stmt")
PY
for s in ba bb bc bd; do
  $PY $B/perbreak_zv.py $s $B/MustFail1135${s}_drop.log > $B/perbreak_${s}_drop.log 2>&1
  echo "perbreak_${s}_drop exit $?"
done
$PY $B/perbreak_zv.py bd $B/MustFail1135bd_stmt.log > $B/perbreak_bd_stmt.log 2>&1
echo "perbreak_bd_stmt exit $?"
date -u '+%Y-%m-%d %H:%M ci_review start'
nice -n 10 timeout 7200 $PY review/ci_review.py > $B/ci_review.log 2>&1
echo "ci_review exit $?"
cd /Users/nathan/Source/choptuik-1135 && nice -n 10 timeout 3600 $PY check_numbers.py --selftest > lean/$B/check_numbers.log 2>&1
echo "check_numbers exit $?"
date -u '+%Y-%m-%d %H:%M done'
exit
}
