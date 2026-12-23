export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/slope7; PY=~/venv/bin/python
$PY -c "import json; d=json.load(open('zero7.json')); print(','.join(d['history'][-1]['p_out']))" > p_test.txt
nice -n 12 $PY -u gtest.py a 0 256 1e-32 30 p_test.txt g_a.json > g_a.log 2>&1 &
nice -n 12 $PY -u gtest.py b 174 256 1e-32 30 p_test.txt g_b.json > g_b.log 2>&1 &
nice -n 12 $PY -u gtest.py c 174 384 1e-44 44 p_test.txt g_c.json > g_c.log 2>&1 &
nice -n 12 $PY -u gtest.py d 129 384 1e-44 44 p_test.txt g_d.json > g_d.log 2>&1 &
wait; echo done > g_done
