PY="nice -n 10 $HOME/venv/bin/python -u"; O=$HOME/weak3; date -u > $O/start_full.txt
$PY argcount.py --M=3 --A=0.3,2.9 --wf=0.3,3 --nA=13 --nwf=27 --out=$O/full --procs=7 --allow_unraw > $O/full.log 2>&1; echo "full rc $?" >> $O/done.txt
$PY argcount.py --M=3 --A=0.3,2.9 --wf=0.3,3 --nA=13 --nwf=27 --out=$O/full --procs=7 --allow_unraw --plant=1.45,1.37 --tag=plant > $O/plant.log 2>&1; echo "plant rc $?" >> $O/done.txt
