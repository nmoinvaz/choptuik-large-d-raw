set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
for d in 140 105 200; do
  OPENBLAS_NUM_THREADS=2 /opt/homebrew/bin/gtimeout 1500 /Users/nathan/Source/venv-1326t/bin/python -B ladder_high_walk.py $O/fifth_kf11 --kf=11,11 --threads=4 --tail=9 --quot=$O/fifth/quot_D200.json --states=$O/fifth_kf9/D$d.npz --D=$d:504 --deg=0
  echo "kf11 $d rc $? $(date -u +%H:%M)"
done
