source ~/Source/out-1326n9/nenv.sh; export LADDER_THREADS=1
# bash n8.sh DIR WALK HELD PART: nodes of solution 8
$PY ladder_nodes.py 8 56 $N/low/$2 $N/nodes/$1 --M=41,49 --J=210,250 --Jlow=250,300 --da=0.002 --nodes=0 --held=$3 --part=$4; echo DONE
