# bash w.sh SOL a "a steps at D = inf" D...: raise a at D = infinity, then walk down at that a
source ~/Source/out-1326n9/nenv.sh; O=$N/low/w$1; export LADDER_THREADS=1; s=$1 A=$2 steps=$3; shift 3
from=~/Source/out-1326law/best/n$s.txt
for a in $steps; do $PY ladder_low.py walk $O $s 17 130 $a --from=$from; from=$O/s${s}_Dinf_M17_J130_a$a.txt; [ -f $from ] || exit 1; done
perl -e 'alarm 1800; exec @ARGV' $PY ladder_low.py walk $O $s 17 130 $A "$@" --from=$from
echo DONE
