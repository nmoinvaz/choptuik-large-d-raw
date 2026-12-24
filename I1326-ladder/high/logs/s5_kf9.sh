set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
for D in 105 140 200; do
/Users/nathan/Source/venv-1326t/bin/python -B ladder_high_walk.py $O/fifth_kf9 --states=$O/fifth/D$D.npz --D=$D:504 --kf=9,9 --deg=0 --threads=4 --tail=5 "--quot=$O/fifth/quot_D{D}.json" || exit 1
done
