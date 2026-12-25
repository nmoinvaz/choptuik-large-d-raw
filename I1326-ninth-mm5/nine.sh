# rows of 9 from the states of below (a 0.03): bash nine.sh D:DIR...   (DIR holds s9_D<D>_M17_J130.npz)
source ~/Source/out-1326n9/nenv.sh
for p in "$@"; do d=${p%:*}; from=$N/s/${p#*:}; $PY ladder_series.py climb $N/s/r9 9 $d $from/s9_D${d}_M17_J130.npz 130 17 25 33; $PY ladder_series.py jrow $N/s/j9 9 $d --from=$N/s/r9 --dJ=-30; done; echo DONE
