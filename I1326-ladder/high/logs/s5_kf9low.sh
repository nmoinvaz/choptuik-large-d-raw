set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
P="/Users/nathan/Source/venv-1326t/bin/python -B"
S=$O/fifth/D82.npz,$O/fifth/D92.npz,$O/fifth/D120.npz,$O/fifth_q9/D170.npz
$P ladder_high_walk.py $O/fifth_kf9 --kf=9,9 --threads=4 --tail=5 --quot=$O/fifth/quot_D200.json --states=$S --D=170:504,120:504,92:504,82:504 --deg=0; echo "walk kf9 rc $?"
