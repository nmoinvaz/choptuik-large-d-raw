cd /home/nathan/Source/choptuik-361s3/solver/inner_conv; O=/home/nathan/Source/out-361s3; P=/home/nathan/Source/venv-1274/bin/python
R=$O/raw4.csv; S=$O/states4
nice -n 10 $P conv_ladder.py run $O/walk4c/Dinf.npz $R --solution=4 --ladder=13:100,17:100,21:100,21:120 --states=$S
nice -n 10 $P conv_ladder.py run $O/seed4_D46.npz $R --solution=4 --ladder=17:100,21:100,21:120 --states=$S
nice -n 10 $P conv_ladder.py run $O/walk4_M17/D250.npz $R --solution=4 --ladder=17:100,21:100,21:120 --states=$S
