set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
P="/Users/nathan/Source/venv-1326t/bin/python -B"
/opt/homebrew/bin/gtimeout 1800 $P ladder_high_restart.py $O/restart_mutate --states=$O/fourth_q9/D747.npz --quot=$O/fourth_q9/quot_D{D}.json --shift=1e-4 --threads=4 --mutate=left
echo "mutated restart rc $? $(date -u +%H:%M)"
S=$O/fifth_kf9/D140.npz,$O/fifth_kf9/D170.npz,$O/fifth_kf9/D200.npz
OPENBLAS_NUM_THREADS=2 /opt/homebrew/bin/gtimeout 4500 $P ladder_high_walk.py $O/fifth_kf9 --kf=9,9 --threads=4 --tail=9 --quot=$O/fifth/quot_D{D}.json --states=$S --D=250:504 --deg=2
echo "walk 250 rc $? $(date -u +%H:%M)"
