#!/bin/bash
# stage.sh: copy the mm5 outputs of #1122 into ~/Source/i1122/stage/I1122-mm5/ and tar them (no raw file over 1 MB expected).
{
R=$HOME/Source/i1122
S=$R/stage/I1122-mm5
[ -e $R/stage ] && { echo "$R/stage exists; move it first"; exit 2; }
mkdir -p $S/tools
for v in base A B; do mkdir -p $S/out_$v; cp $R/out_$v/* $S/out_$v/ 2>/dev/null; done
for b in out_bench out_bench2 out_bench3; do [ -d $R/$b ] && { mkdir -p $S/$b; cp $R/$b/* $S/$b/; }; done
cp $R/*.sh $R/bench_s.py $R/hash_s.py $R/meta.py $R/report_mm5.py $S/tools/ 2>/dev/null
[ -f $R/chain.out ] && cp $R/chain.out $S/
cd $R/stage && tar czf $R/I1122-mm5.tgz I1122-mm5 && ls -l $R/I1122-mm5.tgz && find I1122-mm5 -type f | wc -l && du -sk I1122-mm5
exit
}
