# ind.sh: two series states of solution 3 that the RT walk has not seen: D 8.5 with M 33 and D 8.2 with another a
cd $HOME/Source/out-rt3start; mkdir -p ind; PY=$HOME/Source/venv-1326k/bin/python
$PY repo/solver/rt/series_to_rt.py ind/s3_D8.5_M33_J1000.txt 8.5 ind/m33_8.5.rts > ind/m33_8.5.log 2>&1; echo "rc $?" >> ind/m33_8.5.log
$PY repo/solver/rt/series_to_rt.py ind/q_82b.txt 8.2 ind/a83_8.2.rts > ind/a83_8.2.log 2>&1; echo "rc $?" >> ind/a83_8.2.log
echo END >> ind/all.log
