cd /home/nathan/Source/choptuik-361s3/solver/inner_conv; O=/home/nathan/Source/out-361s3; P=/home/nathan/Source/venv-1274/bin/python
for v in "13:30 0.05 3" "11:30 0.05 3" "13:30 0.04 3" "13:30 0.05 4"; do set -- $v; echo "$1 a $2 L $3"; nice -n 10 $P conv_seed.py $O/rows/rows46.json states/5_D46 $1 --a=$2 --L=$3 2>&1 | cut -c1-210; done
