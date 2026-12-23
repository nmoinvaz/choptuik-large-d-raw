cd ~/w363g/solver/inner_stokes
for j in 8 15; do
  nice -n 10 $HOME/venv/bin/python complex_amp_sector.py twocont /home/sprite/raw363/I363-circle2-sprite/R12K16/sector_R12_K16_$j.jsonl -8 --csv=/home/sprite/out363g/checks/twocont.csv --tag=s$j >> /home/sprite/out363g/checks/twocont.log 2>&1; echo "sector $j rc $?" >> /home/sprite/out363g/checks/twocont.log
done
