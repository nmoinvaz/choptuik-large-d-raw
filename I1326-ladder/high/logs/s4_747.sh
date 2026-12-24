set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
Q=$O/fourth_kf9/D250.npz,$O/fourth_kf9/D300.npz,$O/fourth_kf9/D360.npz,$O/fourth_q9/D425.1.npz,$O/fourth_q9/D519.npz
/Users/nathan/Source/venv-1326t/bin/python -B ladder_high_walk.py $O/fourth_q9 --states=$O/fourth/D747.npz,$O/fourth/D896.npz,$O/fourth/D1291.npz --D=747:1138 --kf=5,5 --deg=0 --threads=4 --tail=5 --quot=$O/fourth/quot_D747.json --qstates=$Q
