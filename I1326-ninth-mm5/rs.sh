# bash rs.sh i/n
source ~/Source/out-1326n9/nenv.sh; export LADDER_THREADS=1
$PY ladder_restep.py ~/Source/choptuik-1326n9/hp/data/all_D_nodes.csv $N/nodes $N/restep/p${1%/*} --part=$1
