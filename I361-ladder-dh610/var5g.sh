cd /home/nathan/Source/choptuik-361s3/solver/inner_conv; O=/home/nathan/Source/out-361s3; P=/home/nathan/Source/venv-1274/bin/python
for a in 0.04 0.05; do echo "a $a go"; nice -n 10 $P conv_seed.py $O/rows/rows46.json states/5_D46 9:40,11:50,13:60,15:70,17:80 --a=$a --L=3 --go=1 --out=$O/seed5_a$a.npz 2>&1 | cut -c1-210; done
