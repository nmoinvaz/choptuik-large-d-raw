source ~/Source/out-1326n9/nenv.sh; export LADDER_THREADS=1 N
cp ~/Source/out-1326n9/mt.py .
for d in 50 48; do $PY mt.py $d; done; echo DONE
