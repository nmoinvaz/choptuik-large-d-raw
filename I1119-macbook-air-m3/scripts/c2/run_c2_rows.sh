#!/bin/bash
# #1119 step 4, cut 2 on macbook-air-m3: after the c2 build, the Jacobian-with-tangents check, the bit rows against step 3 (NEON against
# x86 hashes) and then the memory rows (a2: D 20000 at ks 21000; a1: D 1291 at ks 2400); a memory row waits until the older profile job
# com.i1119.prof_a3 has ended, so no two timed runs overlap. Removes its own launchd job at the end so launchd does not restart it.
R=$HOME/Source/i1119
PY=$HOME/Source/i1122/venv/bin/python
export PATH=$HOME/.cargo/bin:/opt/homebrew/bin:$PATH PYTHONDONTWRITEBYTECODE=1
while [ ! -e $R/raw/build_c2_done.txt ]; do
  [ -e $R/raw/build_c2/exit.txt ] && ! grep -q '^exit 0' $R/raw/build_c2/exit.txt && { echo "build failed" > $R/raw/c2_rows_not_started.txt; launchctl remove com.i1119.c2_rows; exit 1; }
  sleep 30
done
mkdir -p $R/raw/c2
if [ ! -e $R/raw/c2/tangents_check_done ]; then
  cd $R/hp_c2/hp
  HP_HORIZON_RELAXED=1 PYTHONPATH=$R/site_c2 nice -n 10 $PY -X utf8 tangents_check.py $R/state/S13.npz 120 4 > $R/raw/c2/tangents_check_S13_ks120_t4.txt 2>&1
  echo "tangents_check exit $?" >> $R/raw/c2/status.log
  touch $R/raw/c2/tangents_check_done
fi
bash $R/c2/bits_c2_air.sh $R/c2/queue_c2_air.txt $R/raw/c2/bits >> $R/raw/c2/status.log 2>&1
while launchctl list | grep -q com.i1119.prof_a3; do sleep 30; done
bash $R/c2/profair_c2.sh $R/c2/air_c2_a2.txt
bash $R/c2/profair_c2.sh $R/c2/air_c2_a1.txt
launchctl remove com.i1119.c2_rows
