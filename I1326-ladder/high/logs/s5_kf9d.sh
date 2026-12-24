set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
W="/Users/nathan/Source/venv-1326t/bin/python -B ladder_high_walk.py $O/fifth_kf9 --kf=9,9 --threads=4 --tail=5 --quot=$O/fifth/quot_D200.json"
$W --states=$O/fifth/D250_h5.npz --D=250:504 --deg=0; echo "walk 250 rc $?"
$W --states=$O/fifth_kf9/D140.npz,$O/fifth_kf9/D200.npz,$O/fifth_kf9/D250.npz --D=300:504,360:557 --deg=2; echo "walk 300 360 rc $?"
