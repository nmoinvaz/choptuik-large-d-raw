cd /home/nathan/Source/rv-m3/solver/inner_conv; export OPENBLAS_NUM_THREADS=5 OMP_NUM_THREADS=5 RAYON_NUM_THREADS=5; P=/home/nathan/Source/venv-main/bin/python; O=/home/nathan/Source/out-m3rv
nice -n 10 $P second_361_run.py polish $O/centre48_ns.json $O/centre48_full.json > $O/polish.log 2>&1; echo "polish rc $?" > $O/full.rc
nice -n 10 /usr/bin/time -v $P -u second_361_run.py verify $O/centre48_full.json --dd --probe=8 --blk=100,81,80 --kappa=5,4,16 --Jw=130 --Mw=1000 --out $O/full.json > $O/full.log 2>&1; echo "verify rc $?" >> $O/full.rc; echo END >> $O/full.rc
