#!/bin/bash
# At the review fix's commit: MustFail1135t and Axioms1135t again, axcheck's sorryAx control in product_bound's line,
# perbreak's dropped-break and statement-error controls on wrong_product_bound, then ci_review.py and
# check_numbers.py --selftest, one Lean process at a time.
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
export LEAN_NUM_THREADS=2
B=scratch1135/stepv/fix
F=scratch1135/stepv/final
PY=/Users/nathan/venv-314/bin/python
date -u '+%Y-%m-%d %H:%M start'
git rev-parse HEAD
git status --short -- DSS review ../proof ../lean/README.md
for f in Axioms1135t MustFail1135t; do
  s=$(date +%s)
  nice -n 10 timeout 1800 lake env lean review/$f.lean > $B/${f}_ci.log 2>&1
  echo "$f exit $? $(( $(date +%s) - s )) s errors $(grep -c ': error' $B/${f}_ci.log)"
done
$PY $F/axcheck.py review/Axioms1135t.lean $B/Axioms1135t_ci.log > $B/axcheck_ci.log 2>&1
echo "axcheck exit $?"
sed "s/^'DSS.Proposition4.product_bound' depends on axioms: \[/&sorryAx, /" $B/Axioms1135t_ci.log > $B/Axioms1135t_ctl.log
echo "planted lines $(grep -c sorryAx $B/Axioms1135t_ctl.log)"
$PY $F/axcheck.py review/Axioms1135t.lean $B/Axioms1135t_ctl.log > $B/axcheck_ctl.log 2>&1
echo "axcheck_ctl exit $?"
$PY $F/perbreak_zv.py t $B/MustFail1135t_ci.log > $B/perbreak_t_ci.log 2>&1
echo "perbreak_t exit $?"
$PY - <<'PY'
import re
B = "scratch1135/stepv/fix"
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
    log = open("%s/MustFail1135%s_ci.log" % (B, s), encoding="utf-8").read().split("\n")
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
rewrite("t", "wrong_product_bound", "drop")
rewrite("t", "wrong_product_bound", "stmt")
PY
for m in drop stmt; do
  $PY $F/perbreak_zv.py t $B/MustFail1135t_$m.log > $B/perbreak_t_$m.log 2>&1
  echo "perbreak_t_$m exit $?"
done
date -u '+%Y-%m-%d %H:%M ci_review start'
nice -n 10 timeout 7200 $PY review/ci_review.py > $B/ci_review.log 2>&1
echo "ci_review exit $?"
cd /Users/nathan/Source/choptuik-1135 || exit 1
date -u '+%Y-%m-%d %H:%M check_numbers start'
nice -n 10 timeout 3600 $PY check_numbers.py --selftest > lean/$B/check_numbers.log 2>&1
echo "check_numbers exit $?"
date -u '+%Y-%m-%d %H:%M done'
exit
}
