#!/bin/bash
# #1272 M = 5 radius check at xi1 0.13: the known zero's control grid, then the second zero's fine grid
S=<g3>
cd $S
P=$HOME/Source/venv-md720/bin/python
MM=5 XI1=0.13 $P -u gridM.py gctl13 2.69 2.75 7 0.985 1.015 7 2.72 1.00 0.149203482,0.014719036,0.008405335,0.001470342 > grid_gctl13.log 2>&1
echo "gctl13 done $(date -u +%H:%M)" >> progress.txt
MM=5 XI1=0.13 $P -u gridM.py gz2f13 3.635 3.685 11 1.090 1.115 11 3.66 1.10 0.281499016,0.019543295,0.022586727,0.002820509 --seed=$S/sigF_w1.10_K45_J1500_p1280_phys.json > grid_gz2f13.log 2>&1
echo "gz2f13 done $(date -u +%H:%M)" >> progress.txt
