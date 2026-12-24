set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
W="/Users/nathan/Source/venv-1326t/bin/python -B ladder_high_walk.py --kf=9,9 --deg=0 --threads=4 --tail=5 --quot=$O/fourth/quot_D{D}.json"
$W $O/scratch/d170_kf9 --states=$O/fourth_q9/D170.npz --D=170:504
$W $O/scratch/d140_ks650 --states=$O/fourth_kf9/D140.npz --D=140:650
