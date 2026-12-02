#!/bin/bash
# #1146: the shift CSVs and the node-model and table outputs, from the release logs under ROOT (the raw-data repository
# at the commit named in README.md). Output is written beside this script.
{
ROOT=${1:?ROOT}; H=$(cd "$(dirname "$0")" && pwd); cd $H || exit 1
L=I1098-dh170/ladder/D10000; M=I1098-mm5/ladder/D20000; T=I1098-dh610/ladder/D32000; F=I1098-mm5/ladder/D50000
W=I1098-win2/ladder/D100000
nice -n 10 python3 release_shifts.py $ROOT far_shifts.csv 10000:32:$L/rls+$L/rls13+$L/rls13a 10000:48:$L/tail_a \
  20000:32:$M/rls+$M/rls13 20000:48:$M/tail+$M/tail_nk 32000:32:$T/rls+$T/rls13 32000:48:$T/tail \
  50000:32:$F/rls+$F/rls13 50000:48:$F/tail 100000:32:$W/rls+$W/rls13 > /dev/null || exit 1
nice -n 10 python3 release_shifts.py $ROOT ladder_shifts.csv 622:48:I1098-mm5/ladder/D622/tail \
  747:48:I1098-mm5/ladder/D747/tail 896:48:I1098-dh370/ladder/D896/tail 1291:48:I1098-mm5/ladder/D1291/tail \
  1549:48:I1098-mm5/ladder/D1549/tail 2231:48:I1098-mm5/ladder/D2231/tail 2828:48:I1098-mm5/ladder/D2828/tail \
  3214:48:I1098-mm5/ladder/D3214/tail 4000:48:I1098-mm5/ladder/D4000/tail 4628:48:I1098-dh610/ladder/D4628_x706/tail \
  5555:48:I1098-dh370/ladder/D5555/tail+I1098-dh370/ladder/D5555/tail_b 6666:48:I1098-dh610/ladder/D6666/tail+I1098-dh610/ladder/D6666/tail_y 8000:48:I1098-mm5/ladder/D8000/tail \
  > /dev/null || exit 1
nice -n 10 python3 node_model.py far_shifts.csv > node_model.out || exit 1
nice -n 10 python3 table_md.py far_shifts.csv > table_md.out || exit 1
exit 0
}
