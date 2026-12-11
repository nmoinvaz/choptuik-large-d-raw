#!/bin/bash
# one job per line: LABEL K FILE RES
source ~/venv/bin/activate
cd ~/wac78b/solver/matter
job() {
  label=$1; k=$2; f=$3; res=$4
  out=~/outac78b/counts/parts/${label}_k${k//\//_}_${res}.csv
  log=~/outac78b/counts/logs/${label}_k${k//\//_}_${res}.log
  nice -n 10 python -u fluid_css_counts_run.py $label $k $f $res $out > $log 2>&1
  echo "exit $? $label $k $res" >> ~/outac78b/counts/logs/exit_codes.txt
}
export -f job
cat > ~/outac78b/counts/jobs.txt <<EOT
EC 1/3 $HOME/outac78/ec/ec_k13_za05_d20.json R1
EC 1/3 $HOME/outac78/ec/ec_k13_za05_d20.json R2
A 0.01 $HOME/outac78/hA/A/k0.01.json R1
A 0.01 $HOME/outac78/hA/A/k0.01.json R2
A 0.05 $HOME/outac78/hA/A/k0.05.json R1
A 0.05 $HOME/outac78/hA/A/k0.05.json R2
A 0.1 $HOME/outac78/hA/A/k0.1.json R1
A 0.1 $HOME/outac78/hA/A/k0.1.json R2
B 0.01 $HOME/outac78/hB/B/k0.01.json R1
B 0.01 $HOME/outac78/hB/B/k0.01.json R2
B 0.05 $HOME/outac78/hB/B/k0.05.json R1
B 0.05 $HOME/outac78/hB/B/k0.05.json R2
B 0.1 $HOME/outac78/hB/B/k0.1.json R1
B 0.1 $HOME/outac78/hB/B/k0.1.json R2
EOT
cat ~/outac78b/counts/jobs.txt | xargs -P 3 -L 1 bash -c 'job $0 $1 $2 $3'
