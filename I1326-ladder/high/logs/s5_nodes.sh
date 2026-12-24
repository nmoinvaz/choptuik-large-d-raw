set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
wait-arriba log --existing --timeout 90m -p 'refine rc' $O/run/s5_refine.log > /dev/null || exit 1
S=""
for d in 120 140 170 200; do S=$S${S:+,}$O/fifth_kf9/D$d.npz; done
OPENBLAS_NUM_THREADS=2 /opt/homebrew/bin/gtimeout 2400 /Users/nathan/Source/venv-1326t/bin/python -B ladder_high_walk.py $O/fifth_kf9 --kf=9,9,9 --threads=4 --tail=9 --quot=$O/fifth/quot_D200.json --states=$S --D=155:504,185:504 --deg=2
echo "nodes rc $? $(date -u +%H:%M)"
