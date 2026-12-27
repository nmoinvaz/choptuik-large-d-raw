# one small ellipse about a real rate: contour, zeros, refined vector, row in the table
# usage: bash ell.sh STATE TAG RE A B POINTS COLUMNS CSV      (STATE is states/NAME.rts; M from the file)
S=$1; T=$2; RE=$3; A=$4; B=$5; N=$6; K=$7; CSV=$8
X=/home/nathan/Source/out-1331rates/target/quick/rtshoot
P="/home/nathan/Source/venv-1326n/bin/python /home/nathan/Source/choptuik-1331rates/solver/rt/rt_shoot_modes.py"
export RAYON_NUM_THREADS=${TH:-1} OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Source/out-1331rates
echo "== beyn $S $T $(date -u +%T)"
nice -n 12 $X modes $S --beyn=$RE,${IM:-0},$A,$B,$N,$K --out=bey/a_$T.bin > logs/a_$T.log 2>&1; echo "rc $?"
$P zeros $S bey/a_$T.bin --im=-0.02,0.6 --out=bey/v_$T.bin > logs/z_$T.log 2>&1; echo "rc $?"; tail -4 logs/z_$T.log
nice -n 12 $X modes $S --vectors=bey/v_$T.bin --refine=2 --out=bey/r_$T.bin > logs/r_$T.log 2>&1; echo "rc $?"
$P kinds 2 $S bey/r_$T.bin logs/r_$T.log --csv=$CSV | tail -3
echo "== done $T $(date -u +%T)"
