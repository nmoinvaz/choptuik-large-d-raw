cd /home/nathan/Source/choptuik-361s3/solver/inner_conv; O=/home/nathan/Source/out-361s3; P=/home/nathan/Source/venv-1274/bin/python
W=1000,1000,300,300,100,100,30,30,10,10,3,3,1,1,0.3,0.3,0.1,0.1
for v in "7:30 0.05" "9:40 0.04" "9:40 0.05" "9:40 0.03"; do set -- $v; echo "$1 a $2 slowW"; nice -n 10 $P conv_seed.py $O/rows/rows46.json states/5_D46 $1 --a=$2 --L=3 --W=$W 2>&1 | cut -c1-210; done
