cd ~/w361cs
DL="100,$(cat ~/out361cs/Dlist.txt)"
for MJ in "11 30" "11 46" "11 62" "15 46" "15 62" "21 46" "21 62" "7 46" "9 46"; do
  set -- $MJ
  nice -n 10 ~/venv/bin/python solver/inner_conv/series_second.py finite --M $1 --J0 $2 --D "$DL" --state ~/out361cs/states/inf_M$1_J46.npy --out ~/out361cs/finite_down.csv
done
