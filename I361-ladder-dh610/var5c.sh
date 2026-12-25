cd /home/nathan/Source/choptuik-361s3/solver/inner_conv; O=/home/nathan/Source/out-361s3; P=/home/nathan/Source/venv-1274/bin/python
for v in "0.05 3" "0.04 3" "0.05 2" "0.04 4"; do set -- $v; echo "a $1 L $2 small J"; nice -n 10 $P conv_seed.py $O/rows/rows46.json states/5_D46 9:10,9:16,9:24,9:32,11:40 --a=$1 --L=$2 2>&1 | cut -c1-210; done
