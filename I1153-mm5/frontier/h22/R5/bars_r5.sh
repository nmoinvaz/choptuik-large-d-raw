#!/bin/bash
# bars_r5.sh W : bars b and c (t5 m454 = m408's R4) on W(N-1)_r5 against the kept-plan W(N-1); the neighbour of W65 is W66 and of W66 W65. Bar e: chk_rp_c.py (walk check).
# Bars a and d: the pilot's log and planchk/point_check.sh W<w>_r5. replan_delta_check.py is t5's (R5/, sha256 16 in README).
W=${1:?W65 or W66}; w=${W#W}; N=$((w+1)); NB=$([ "$w" = 65 ] && echo W66 || echo W65)
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22; PY=$HOME/Source/venv-1274/bin/python
RC=$HOME/Source/choptuik-1153q/hp/i1153/replan_check.py
j() { ls $1/nh*_M320.json | grep -v ckpt; }
NEW=$(j $H/${W}_r5); STO=$(j $H/$W); NBJ=$(j $H/$NB)
echo "new $NEW"; echo "stored $STO"; echo "neighbour $NBJ"
echo "=== b: replan_check.py selftest"; nice -n 10 $PY -I $RC --selftest; echo "rc $?"
echo "=== b: replan_check.py selftest --mutate=bar (must be 1)"; nice -n 10 $PY -I $RC --selftest --mutate=bar; echo "rc $?"
echo "=== b: replan_check.py ${W}_r5 vs $W"; nice -n 10 $PY -I $RC $NEW $STO; echo "rc $?"
echo "=== c: replan_delta_check ${W}_r5, stored $W, neighbour $NB"; nice -n 10 python3 -I $H/R5/replan_delta_check.py $NEW $STO $NBJ; echo "rc $?"
echo "=== e: walk check chk_rp_c.py (point $N, D0 of lane_tools.py d0)"; nice -n 10 $PY -I $H/chk_rp_c.py $NEW "$($PY -I $H/lane_tools.py d0 $N)" ${NEW%.json}.npz $N; echo "rc $?"
