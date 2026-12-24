set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
Q=$O/fourth_kf9/D250.npz,$O/fourth_kf9/D300.npz,$O/fourth_kf9/D360.npz,$O/fourth_q9/D425.1.npz,$O/fourth_q9/D519.npz
W="/Users/nathan/Source/venv-1326t/bin/python -B ladder_high_walk.py $O/fourth_q9 --kf=5,5 --threads=4 --tail=5 --quot=$O/fourth/quot_D747.json --qstates=$Q"
$W --states=$O/fourth_q9/D747.npz,$O/fourth/D896.npz,$O/fourth/D1291.npz --D=1000:1515 --deg=2 || exit 1
$W --states=$O/fourth/D1291.npz --D=1291:1954 --deg=0
