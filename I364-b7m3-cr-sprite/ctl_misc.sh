#!/bin/bash
cd ~/w364cr/solver/proof
O=$HOME/out364cr
PY=$HOME/venv/bin/python
echo "conj: analyze on mut_conj.json"; nice -n 10 $PY b7_M3_complex_check.py analyze --in=$O/mut_conj.json > $O/ctl_conj_analyze.log 2>&1; echo "  -> exit $? (want 1)"
echo "analyze clean base+all sets"; nice -n 10 $PY b7_M3_complex_check.py analyze --in=$O/base.json --also=$O/small.json,$O/big.json,$O/worst.json > $O/analyze_all.log 2>&1; echo "  -> exit $? (want 0)"
echo "krawczyk clean"; nice -n 10 $PY b7_M3_complex_check.py krawczyk > $O/krawczyk_u.log 2>&1; echo "  -> exit $? (want 0)"
echo "krawczyk J1 chain 128.4"; nice -n 10 $PY b7_M3_complex_check.py krawczyk --lnCE=113.368 --lnn=128.4 > $O/krawczyk_j1.log 2>&1; echo "  -> exit $? (want 0)"
echo "krawczyk kappa=100"; nice -n 10 $PY b7_M3_complex_check.py krawczyk --kappa=100 > /dev/null 2>&1; echo "  -> exit $? (want 1)"
echo "krawczyk E1e6"; nice -n 10 $PY b7_M3_complex_check.py krawczyk --mutate=E1e6 > /dev/null 2>&1; echo "  -> exit $? (want 1)"
