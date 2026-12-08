#!/bin/bash
# #1220 follow-up on win2 (t3b, loop2): grade_loop_1220.sh with OUT = I1220-win2/loop2/grade and the D folders named on the command line
# (required). It was: for each D<D>_chain with "kstar rc 0", the record (make_records_win2.sh, as D 74's), the grade against
# criteria.md section 26 (grade_below216.py: B1 where grid146 has the D, B2a-B2d, B3; its G is not graded here, the predicted distance 1 is a placeholder; grade_1220b.py --d150 --slack=2: S2, S3)
# and R2 (jump iterations <= 3). Outputs in I1220-win2/loop/grade/; summary.tsv one line per D.
#     bash grade_loop2_1220.sh D_chain ...
{
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
RB=/c/Users/nathan/Source/i1177-run
R=/c/Users/nathan/Source/raw-i1177-win2/I1220-win2
RW=C:/Users/nathan/Source/raw-i1177-win2/I1220-win2
export HP=D:/choptuik-i1177/hp PY=C:/Users/nathan/Source/venv-i1177/Scripts/python.exe PYTHONPATH=C:/Users/nathan/Source/site_d100k
GRID=C:/Users/nathan/Source/raw-pinned-i1177/I1177-win2/step3/plan_below216/grid146.csv
REF=$RW/D150.0_chain_rls13
OUT=$R/loop2/grade
mkdir -p $OUT
cd $R
LIST=${*:?"name the D<D>_chain folders to grade"}
for n in $LIST; do
  d=${n#D}; d=${d%_chain}
  grep -q '^kstar rc 0' $n/run.log 2>/dev/null || { printf '%s\tno kstar rc 0\n' "$d" >> $OUT/summary.tsv; continue; }
  if [ ! -s $n/record.jsonl ]; then bash $RB/make_records_win2.sh $RW ${d}_chain > $OUT/rec_$n.txt 2>&1; fi
  [ -s $n/record.jsonl ] || { printf '%s\trecord failed\n' "$d" >> $OUT/summary.tsv; continue; }
  $PY $RB/grade_below216.py $RW $d $GRID 1 --dir=$n > $OUT/grade_$n.txt 2>&1
  $PY $RB/grade_1220b.py $RW/$n $REF --d150 --slack=2 --full > $OUT/s2s3_$n.txt 2>&1
  it=$(grep -o -E 'converged in [0-9]+ iterations' $OUT/grade_$n.txt | grep -o -E '[0-9]+')
  fails=$(grep -h '^FAIL' $OUT/grade_$n.txt $OUT/s2s3_$n.txt | cut -d: -f1 | grep -v ' G$' | tr '\n' ' ')
  rec=$($PY -c "import json; r=[json.loads(l) for l in open('$n/record.jsonl') if l.strip()][-1]; print(r['Delta'], r['err_sum'])")
  printf '%s\t%s\tjump_iterations %s\tFAIL %s\n' "$d" "$rec" "$it" "${fails:-none}" >> $OUT/summary.tsv
done
echo "end $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $OUT/summary.tsv
exit
}
