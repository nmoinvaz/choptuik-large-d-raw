#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Source/out-360s5
for spec in "$@"; do
  n=${spec%%:*}; a=${spec#*:}
  timeout 900 /home/nathan/Source/venv-m937/bin/python cc_np.py $n ${a//,/ } >> cc/$n.json 2>> cc/$n.err; echo "$n rc $?" >> cc/rc.log
done
