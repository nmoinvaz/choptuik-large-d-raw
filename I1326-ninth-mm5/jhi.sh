# the table's rows at high D: the J 100 states checked at J 80, the J 130 ones at J 100
cd ~/Source/out-1326n9
DJ=--dJ=-20 bash jr.sh 5 h5 2000 4000 8000 16000 32000
DJ=--dJ=-20 bash jr.sh 6 h6 4000 8000 16000 32000
DJ=--dJ=-30 bash jr.sh 5 r5 300 519 1000
DJ=--dJ=-30 bash jr.sh 6 r6 519 1000 2000
DJ=--dJ=-20 bash jr.sh 5 h5 100000 360 400 747 1291 3000 5000
DJ=--dJ=-20 bash jr.sh 6 h6 100000 300 360 400 747 1291 3000 5000
echo ALL
