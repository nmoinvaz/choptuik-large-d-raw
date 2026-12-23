#!/bin/zsh
cd ~/w366r/solver/proof
o=~/out366r/b7; rm -f $o/redo_exits.txt
( nice -n 10 ~/venv/bin/python b8m_lc.py 4 73.89 --rA=2e-6 --rW=2e-6 --lip --zb=0.0089 --lipout=$o/lip2.json --log=$o/lc2.log > $o/lc2.out 2>&1; echo "b8m_lc exit $?" >> $o/redo_exits.txt ) &
( nice -n 10 ~/venv/bin/python b7_adjoint.py adjoint --box=b7_box.json --xil=0.0922 --out=$o/adj2.json > $o/adj2.out 2>&1; echo "b7_adjoint exit $?" >> $o/redo_exits.txt ) &
( nice -n 10 ~/venv/bin/python b5_label.py check > $o/labelcheck.out 2>&1; echo "b5_label check exit $?" >> $o/redo_exits.txt ) &
wait
