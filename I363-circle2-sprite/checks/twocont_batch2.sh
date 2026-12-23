cd ~/w363g/solver/inner_stokes
D=~/raw363/I363-circle2-sprite/R12K16
for spec in "14 -3" "10 -1" "9 -8"; do
  set -- $spec
  nice -n 10 $HOME/venv/bin/python complex_amp_sector.py twocont $D/sector_R12_K16_$1.jsonl $2 --csv=/home/sprite/out363g/checks/twocont.csv --tag=s$1 >> /home/sprite/out363g/checks/twocont.log 2>&1; echo "sector $1 rc $?" >> /home/sprite/out363g/checks/twocont.log
done
