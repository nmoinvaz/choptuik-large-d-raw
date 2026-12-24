set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
P="/Users/nathan/Source/venv-1326t/bin/python -B"
wait-arriba log --existing --timeout 90m -p 'walk 250 rc' $O/run/s5_high.log > /dev/null || exit 1
OPENBLAS_NUM_THREADS=2 /opt/homebrew/bin/gtimeout 1800 $P -u ladder_reduce.py $O/fourth_q9/D250.npz $O/scratch/d250_stage3/D250.npz --D=250 --ks=504 --kf=7 --tail=7 --quot=$O/fourth_q9/quot/quot_D250.json --near=1e-10 --approach=held --dt=0.05 --dt_max=0.2 --threads=4 > $O/scratch/d250_stage3/D250.log 2>&1
echo "stage3 D 250 rc $? $(date -u +%H:%M)"
S=""; D=""
for d in 120 92 105 140 170 200 250; do
  [ -f $O/fifth_kf9/D$d.npz ] || continue
  S=$S${S:+,}$O/fifth_kf9/D$d.npz; D=$D${D:+,}$d:504
done
OPENBLAS_NUM_THREADS=2 /opt/homebrew/bin/gtimeout 5400 $P ladder_high_walk.py $O/fifth_kf9 --kf=9,9 --threads=4 --tail=9 --quot=$O/fifth/quot_D200.json --states=$S --D=$D --deg=0
echo "refine rc $? $(date -u +%H:%M)"
