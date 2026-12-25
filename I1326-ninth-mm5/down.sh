# bash down.sh SOLUTION TXT_AT_D_INFINITY: M 17 J 130 state at D = infinity, then down in D, each from the last two by a line in 1/n
source ~/Source/out-1326n9/nenv.sh; s=$1; W=$N/s/down$s; mkdir -p $W; O2=~/Source/out-1326n9
PYTHONPATH=$C $PY - $2 $W/start.txt <<'PY'
import sys, ladder_n as L
M, J, a, w, Y, Z = L.read(sys.argv[1]); L.write(sys.argv[2], 17, 130, a, w, L.fit(Y, 17, 130), L.fit(Z, 17, 130))
PY
$PY ladder_n.py solve $W/start.txt $W/s${s}_Dinf_M17_J130.npz inf || exit 1; $PY ladder_n.py residual $W/s${s}_Dinf_M17_J130.npz
$PY ladder_series.py walk $W $s 130 17 100000 32000 16000 8000 5000 4000 3000 2000 1291 1000 747 519 400 360 300 250 200 --single --points=2 --from=$W/s${s}_Dinf_M17_J130.npz; echo DONE
