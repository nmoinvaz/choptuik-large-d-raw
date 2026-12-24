cd ~/w361cs
DL="100,70,60,50,45,40,37,34,31,28,25,22,19"
for MJ in "15 80" "21 80" "15 110" "21 110"; do
  set -- $MJ
  nice -n 10 ~/venv/bin/python solver/inner_conv/series_second.py finite --M $1 --J0 $2 --D "$DL" --state ~/out361cs/states/inf_M$1_J46.npy --out ~/out361cs/finite_deep.csv
done
