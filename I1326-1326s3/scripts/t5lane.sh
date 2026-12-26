# tied solves with --tail=5 in turn: t5lane.sh NAME M KF D:STATE ...   (STATE from RAW; into runs/NAME)
R=D:/choptuik-raw-1326s3/I1326-1326s3
PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
N=$1 M=$2 KF=$3; shift 3
mkdir -p $R/runs/$N; cp $R/runs/wq32/quot.json $R/runs/$N/
for a in "$@"; do
    D=${a%%:*} S=$R/${a#*:}
    wait-arriba file $S --timeout 6h || { echo "no state $S"; continue; }
    $PY -u ladder_reduce.py $S $R/runs/$N/D$D.npz --D=$D --M=$M --kf=$KF --tail=5 --quot=$R/runs/$N/quot.json --approach=held --ks=500 --kc=330 --threads=2
    echo "$N D $D exit $?"
    RAYON_NUM_THREADS=1 $PY -u D:/choptuik-1326s3-out/scripts/ksrows.py $R/runs/$N/D$D.npz
done
