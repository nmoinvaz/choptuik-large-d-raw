# usage: bash walk1.sh NAME STATE TO [extra args]: a walk from STATE to D=TO into walks/NAME
cd /home/nathan/Source/out-1331rates
N=$1; S=$2; TO=$3; shift 3
export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1
date -u +%T
nice -n 12 target/quick/rtshoot walk walks/$N $S --to=$TO "$@"
echo "exit $?"
date -u +%T
