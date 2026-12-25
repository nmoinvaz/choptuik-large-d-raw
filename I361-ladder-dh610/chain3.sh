cd /home/nathan/Source/choptuik-361s3/solver/inner_conv; O=/home/nathan/Source/out-361s3; P=/home/nathan/Source/venv-1274/bin/python
R=$O/raw3.csv; S=$O/states3
nice -n 10 $P conv_ladder.py run $O/walk3_M13/Dinf.npz $R --solution=3 --ladder=17:100,21:100,21:140 --states=$S
nice -n 10 $P conv_ladder.py run $O/seed3_D46_hi.npz $R --solution=3 --ladder=17:120,21:120,21:160 --states=$S
nice -n 10 $P conv_ladder.py run $O/walk3_M13/D250.npz $R --solution=3 --ladder=17:100,21:100,21:140 --states=$S
nice -n 10 $P conv_ladder.py run $O/walk3_M13/D1291.npz $R --solution=3 --ladder=17:100,21:100,21:140 --states=$S
