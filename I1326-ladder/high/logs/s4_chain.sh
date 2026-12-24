set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
R="/Users/nathan/Source/venv-1326t/bin/python -B ladder_high_restart.py $O/restart_1e-4 --quot=$O/fourth_q9/quot_D{D}.json --shift=1e-4 --threads=4"
$R --states=$O/fourth_q9/D1291.npz; echo "restart 1291 rc $?"
bash $O/run/d170_test.sh; echo "d170 test rc $?"
$R --states=$O/fourth_q9/D1000.npz,$O/fourth_q9/D747.npz; echo "restart 1000,747 rc $?"
