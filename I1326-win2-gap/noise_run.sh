#!/bin/bash
# re-tune the corner points of each grid at 192 bits (gap_count.py noise --list), $(cat procs) at a time
. /d/choptuik-gapcount-out/env.sh
cd $SRC
$PY gap_count.py noise --dir=$OUT --list | tr -d "\r" | while read g A w f; do
  mkdir -p $OUT/gap$g/noise
  [ -s $OUT/gap$g/noise/p${A}_${w}.json ] && continue
  echo "$g $A $w $f"
done | tee $OUT/noise_list.txt
cat $OUT/noise_list.txt | xargs -P 2 -L 1 bash -c '. /d/choptuik-gapcount-out/env.sh; cd $SRC; r=; [ $0 = 2 ] && r=--rho=0.15; nice -n 10 $PY third_zero.py tune --M=3 --h_lin=1e30 --prec=192 --num_tol=1e-30 --num_n=30 $r --A=$1 --w=$2 --from=$3 --out=$OUT/gap$0/noise/p$1_$2.json --log=$OUT/gap$0/noise/p$1_$2.log > /dev/null 2>&1; echo "gap $0 A $1 w $2 exit $?"'
echo "== done $(date -u +%H:%M:%S)"
