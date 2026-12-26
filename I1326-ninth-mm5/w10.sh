source ~/Source/out-1326n9/nenv.sh; export LADDER_THREADS=1
R=$N/raw; O=$N/other9/walk; mkdir -p $O
F=$(ls $N/nodes/s9n*/s9_D78.3027_M57_J250_a0.028.txt | head -1),$(ls $N/other9/D78.3027/s9x_D77_M49_J210_a0.028.txt)
$PY ladder_low.py walk $O 9 25 210 0.028 90 105 130 180 280 600 2000 100000 --from=$F; echo DONE
