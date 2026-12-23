cd ~/w363g/solver/inner_stokes
P="nice -n 10 $HOME/venv/bin/python complex_amp_cells.py"
R=~/raw363/I363-contour-sprite
O=$1
rm -f $O/cells_poles.csv
$P test $R/walkc_4.jsonl - --arg=-2.4737 --expect="0.9506,-0.0063" --csv=$O/cells_poles.csv > $O/find_a.log 2>&1; echo rc $? >> $O/find_a.log
$P test $R/walkc_4.jsonl - --arg=-2.1842 --leg=-0.1 --expect="0.9875,-0.099;0.9768,-0.0307;0.9154,-0.0127;0.8123,0.0789" --csv=$O/cells_poles.csv > $O/find_b.log 2>&1; echo rc $? >> $O/find_b.log
$P test $R/walkc_4.jsonl - --arg=-2.4737 --expect="0.9506,-0.0063" --mutate=tol > $O/find_a_mut_tol.log 2>&1; echo rc $? >> $O/find_a_mut_tol.log
$P test $R/walkc_4.jsonl - --arg=-2.1842 --leg=-0.1 --expect="0.9875,-0.099" --mutate=tol > $O/find_b_mut_tol.log 2>&1; echo rc $? >> $O/find_b_mut_tol.log
