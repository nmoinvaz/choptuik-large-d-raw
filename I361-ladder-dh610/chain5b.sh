cd /home/nathan/Source/choptuik-361s3/solver/inner_conv; O=/home/nathan/Source/out-361s3; P=/home/nathan/Source/venv-1274/bin/python
R=$O/raw5b.csv; S=$O/states5
nice -n 10 $P conv_ladder.py run $O/walk5_M17/Dinf.npz $R --solution=5 --ladder=21:100,25:100,25:140 --states=$S
nice -n 10 $P conv_ladder.py run $O/seed5_D46_M17.npz $R --solution=5 --ladder=21:100,25:100,25:140 --states=$S
nice -n 10 $P conv_ladder.py run $O/walk5_M17/D1291.npz $R --solution=5 --ladder=21:100,25:100,25:140 --states=$S
