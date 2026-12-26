# bash nd.sh SOL D_LOW DIR [ladder_nodes options]: the nodes of one solution
source ~/Source/out-1326n9/nenv.sh; export LADDER_THREADS=1; s=$1 l=$2 o=$3; shift 3
$PY ladder_nodes.py $s $l $N/low/w$s $N/nodes/$o "$@"; echo DONE
