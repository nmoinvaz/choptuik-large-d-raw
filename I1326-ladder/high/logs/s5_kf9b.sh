set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
S=$O/fifth_kf9/D105.npz,$O/fifth_kf9/D140.npz,$O/fifth_kf9/D200.npz
/Users/nathan/Source/venv-1326t/bin/python -B ladder_high_walk.py $O/fifth_kf9 --states=$S --D=212:504,225:504,250:504,300:504,360:557 --kf=9,9 --deg=2 --threads=4 --tail=5 --quot=$O/fifth/quot_D200.json
