cd /home/nathan/Source/choptuik-361s3/solver/inner_conv; O=/home/nathan/Source/out-361s3; P=/home/nathan/Source/venv-1274/bin/python
for v in "9:40 0.05 3" "9:40 0.04 3" "9:40 0.06 3"; do set -- $v; echo "D58 $1 a $2 L $3"; nice -n 10 $P conv_seed.py $O/rows/rows5hi.json states/5_D58 $1 --a=$2 --L=$3 2>&1 | cut -c1-210; done
