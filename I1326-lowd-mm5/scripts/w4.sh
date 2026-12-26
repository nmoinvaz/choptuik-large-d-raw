# w4.sh: solution 3 on down with the center series, once q1 has ended
$HOME/.local/bin/wait-arriba log --pattern "^END" --existing --interval 5s --timeout 40m $HOME/Source/out-lowd/q2.log > /dev/null 2>&1
cd ~/Source/out-lowd; export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; PY=~/Source/venv-1326t/bin/python; date -u +%T > w4.log
$PY series_low.py walk s3 3 7.3 7 --seed=none --aim=1e-6 --Jmin=1900 --Jmax=3600 --dJ=200 >> w4.log 2>&1
$PY series_low.py walk s3 3 6.7 6.4 --seed=none --aim=1e-6 --Jmin=2300 --Jmax=4400 --dJ=300 >> w4.log 2>&1
echo END >> w4.log
