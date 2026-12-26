# bash p3.sh SOL D FROMSTATE "M J a"...
source ~/Source/out-1326n9/nenv.sh; O=$N/low; export LADDER_THREADS=1; s=$1 d=$2 from=$3; shift 3
for c in "$@"; do set -- $c; perl -e 'alarm 900; exec @ARGV' $PY ladder_low.py walk $O/a$s $s $1 $2 $3 $d --from=$from; done
echo DONE
