set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
/Users/nathan/Source/venv-1326t/bin/python -B ladder_high_walk.py /Users/nathan/Source/out-1326hi/fourth_kf9 --states=/Users/nathan/Source/out-1326hi/fourth_77/D140.npz,/Users/nathan/Source/out-1326hi/fourth_77/D200.npz --D=140:504,200:504 --kf=9,9 --deg=0 --threads=4 --tail=5 "--quot=/Users/nathan/Source/out-1326hi/fourth/quot_D{D}.json" || exit 1
N=/Users/nathan/Source/out-1326hi/fourth_kf9/D140.npz,/Users/nathan/Source/out-1326hi/fourth_kf9/D200.npz,/Users/nathan/Source/out-1326hi/fourth_kf9/D250.npz,/Users/nathan/Source/out-1326hi/fourth_kf9/D300.npz,/Users/nathan/Source/out-1326hi/fourth_kf9/D360.npz
D=140,170,200,250,300,360,425.1,519
mkdir -p /Users/nathan/Source/out-1326hi/fourth_q9/quot /Users/nathan/Source/out-1326hi/scratch/q9_mutate
/Users/nathan/Source/venv-1326t/bin/python -B ladder_high_q9.py /Users/nathan/Source/out-1326hi/scratch/q9_mutate --nodes=$N --D=$D "--quot=/Users/nathan/Source/out-1326hi/fourth/quot_D{D}.json" --mutate=node > /Users/nathan/Source/out-1326hi/scratch/q9_mutate/run.log; echo "q9 mutated rc $?"
/Users/nathan/Source/venv-1326t/bin/python -B ladder_high_q9.py /Users/nathan/Source/out-1326hi/fourth_q9/quot --nodes=$N --D=$D "--quot=/Users/nathan/Source/out-1326hi/fourth/quot_D{D}.json" > /Users/nathan/Source/out-1326hi/fourth_q9/quot/q9.log; echo "q9 rc $?"
cat /Users/nathan/Source/out-1326hi/fourth_q9/quot/q9.log
S=""; for d in 140 170 200 250 300 360 425.1 519; do S=$S${S:+,}/Users/nathan/Source/out-1326hi/fourth_77/D$d.npz; done
/Users/nathan/Source/venv-1326t/bin/python -B ladder_high_walk.py /Users/nathan/Source/out-1326hi/fourth_q9 --states=$S --D=250:504,300:504,360:557,140:504,170:504,200:504,425.1:655,519:796 --kf=7,7 --deg=0 --threads=4 --tail=5 "--quot=/Users/nathan/Source/out-1326hi/fourth_q9/quot/quot_D{D}.json"
