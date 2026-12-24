# NAME A WF nA nwf PROCS EXTRA: one box, then the same with a planted zero, from a copy of the cache
O=$HOME/weak3; n=$1; mkdir -p $O/$n; cp $O/low_seed.jsonl $O/$n/cache.jsonl; PY="nice -n 10 $HOME/venv/bin/python -u"
B="--M=3 --A=$2 --wf=$3 --nA=$4 --nwf=$5 --procs=$6 --m3wall=150 --cache=$O/$n/cache.jsonl --out=$O/$n --allow_unraw"
$PY argcount.py $B --tag=$n > $O/$n.log 2>&1; echo "$n rc $?" >> $O/done.txt
$PY argcount.py $B --tag=${n}_plant --plant=$7 > $O/${n}_plant.log 2>&1; echo "${n}_plant rc $?" >> $O/done.txt
