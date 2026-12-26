# bash ms.sh SOL M OUTDIR D... [--part=i/n]
source ~/Source/out-1326n9/nenv.sh; export LADDER_THREADS=1; s=$1 M=$2 o=$3; shift 3
$PY ladder_mstep.py $s $M $N/nodes $N/nodes/$o "$@"; echo DONE
