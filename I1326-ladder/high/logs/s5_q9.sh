set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
P="/Users/nathan/Source/venv-1326t/bin/python -B"
N=/Users/nathan/Source/out-1326c/q74/s5.npz
for d in 105 140 200 212 225 250 300 360; do N=$N,$O/fifth_kf9/D$d.npz; done
D=82,92,120,170,425.1,519
mkdir -p $O/fifth_q9/quot $O/scratch/q9_s5_mutate
$P ladder_high_q9.py $O/scratch/q9_s5_mutate --nodes=$N --D=$D --quot=$O/fifth/quot_D200.json --mutate=node > $O/scratch/q9_s5_mutate/run.log; echo "q9 mutated rc $?"
$P ladder_high_q9.py $O/fifth_q9/quot --nodes=$N --D=$D --quot=$O/fifth/quot_D200.json > $O/fifth_q9/quot/q9.log; echo "q9 rc $?"
cat $O/fifth_q9/quot/q9.log
W="$P ladder_high_walk.py $O/fifth_q9 --kf=7,7 --threads=4 --tail=5 --quot=$O/fifth_q9/quot/quot_D{D}.json"
S=""; for d in 82 92 105 120 140 170 200; do S=$S${S:+,}$O/fifth/D$d.npz; done
$W --states=$S --D=82:504,92:504,120:504,170:504 --deg=0; echo "walk low rc $?"
$W --states=$O/fifth_kf9/D250.npz,$O/fifth_kf9/D300.npz,$O/fifth_kf9/D360.npz --D=425.1:655,519:796 --deg=2; echo "walk high rc $?"
