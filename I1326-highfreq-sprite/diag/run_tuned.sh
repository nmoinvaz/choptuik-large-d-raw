cd ~/w1326hf/solver/inner_stokes; P=~/hf25seed/hf/gap3/pts
for pt in 0.750000_2.050000 0.750000_2.650000 0.250000_2.850000 1.650000_2.550000 1.250000_1.950000 0.250000_1.050000; do A=${pt%_*}; w=${pt#*_}
p=$(~/venv/bin/python -c "
import json;d=json.load(open('$P/p${pt}_1.json'));print(','.join(d['p_tuned'][:4]))")
nice -n 10 ~/venv/bin/python arc_sing.py trace --p=$p --A=$A --w=$w --M=3 --rho=0.12 --prec=128 --num_tol=1e-22 --num_n=40 --out=$HOME/out1326hf/diag/tuned_$pt.csv --every=1 --cpu_limit=300
done
