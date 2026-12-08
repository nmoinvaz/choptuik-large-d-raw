#!/bin/bash
# #1220 follow-up on win2 (t3b, loop2): push_loop_1220.sh with the grades in loop2/grade, mkrec_loop2_1220.py and loop2/push_far.sh. It was: each solve that passed every graded rule (loop/grade/summary.tsv "FAIL none") gets grade.txt and
# grade_s2s3.txt in its run folder and a record folder I1177-win2/below216_records/D<D>/record (mkrec_below216.py, its README
# citing criteria sections 25 and 26); D already there in origin are left alone. Then both folders are pushed by push_far.sh.
{
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
RB=/c/Users/nathan/Source/i1177-run
LV=/c/Users/nathan/Source/raw-i1177-win2
LVW=C:/Users/nathan/Source/raw-i1177-win2
PY=C:/Users/nathan/Source/venv-i1177/Scripts/python.exe
G=$LV/I1220-win2/loop2/grade
grep -q "sections 25, 26 and 28 to 30" $RB/mkrec_loop2_1220.py || { echo "mkrec_loop2_1220.py is not the loop2 one"; exit 2; }
git -C $LV fetch -q origin || exit 3
HAVE=$(git -C $LV ls-tree --name-only origin/main I1177-win2/below216_records/ | sed 's|.*/D||')
n=0
while IFS=$'\t' read -r d rec it fails; do
  [ "$fails" = "FAIL none" ] || continue
  echo "$HAVE" | grep -qx "$d" && continue
  cp -p $G/grade_D${d}_chain.txt $LV/I1220-win2/D${d}_chain/grade.txt
  cp -p $G/s2s3_D${d}_chain.txt $LV/I1220-win2/D${d}_chain/grade_s2s3.txt
  $PY $RB/mkrec_loop2_1220.py $LVW D${d}_chain $LVW/I1220-win2/D${d}_chain $d chain || { echo "mkrec $d failed"; continue; }
  n=$((n + 1))
done < $G/summary.tsv
echo "records made: $n"
bash $LV/I1220-win2/loop2/push_far.sh $LV I1220-win2 "I1220-win2: records and grades of the loop2 full solves (criteria 25, 26, 28 to 30)"
bash $LV/I1220-win2/loop2/push_far.sh $LV I1177-win2/below216_records "I1177-win2/below216_records: the #1220 loop2 solves that passed (D 173.5-215.13125)"
exit 0
}
