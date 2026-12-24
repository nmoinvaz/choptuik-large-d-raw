set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
S=""
for d in 140 155 170 200; do S=$S${S:+,}$O/fifth_kf9/D$d.npz; done
OPENBLAS_NUM_THREADS=2 /opt/homebrew/bin/gtimeout 2700 /Users/nathan/Source/venv-1326t/bin/python -B ladder_high_walk.py $O/fifth_kf9 --kf=7,9,9 --threads=4 --tail=9 --quot=$O/fifth/quot_D200.json --states=$S --D=250:504 --deg=3
echo "node 250 rc $? $(date -u +%H:%M)"
