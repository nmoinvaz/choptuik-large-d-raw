cd ~/w361cs
for M in 1 3 5 7 9 11 13 15 17 19 21; do
  f=$(ls ~/out361cs/states/inf_M${M}_J46.npy)
  nice -n 10 ~/venv/bin/python solver/inner_conv/series_second.py jtable --M $M --Js 10,14,18,22,26,30,34,38,42,46,50,54,58,62 --state $f --out ~/out361cs/jtable.csv
done
