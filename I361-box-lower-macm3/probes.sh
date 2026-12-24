#!/bin/bash
O=/Users/nathan/Source/out-361box3
$O/drive.sh centre_p1000 centre --amin=7/8000 --bmax=1/1000 --cdeg=5 --out=$O/centre_p1000.json.gz &
$O/drive.sh centre_p300 centre --amin=77/24000 --bmax=1/300 --cdeg=5 --out=$O/centre_p300.json.gz &
wait
for p in p1000 p300; do
  $O/drive.sh probe_$p interval 0 --cut=1 --centre=$O/centre_$p.json.gz --out=$O/probe_$p
done
$O/drive.sh probe_p1000_L151 interval 0 --cut=1 --L=151 --centre=$O/centre_p1000.json.gz --out=$O/probe_p1000_L151
