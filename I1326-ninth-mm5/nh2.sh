source ~/Source/out-1326n9/nenv.sh
W8=$N/low/w8hi; O=$N/nodes/s8h
cp $O/s8_D682.33_M49_J170_a0.0205.txt $W8/
for d in 682.33 2668.2 inf; do bash ~/Source/out-1326n9/n8.sh s8h w8hi $d 0/1; f=$(ls $O/s8_D${d}_M49_J170_a0.0205.txt 2>/dev/null); if [ -n "$f" ]; then cp $f $W8/s8_D${d}_M49_J170_a0.0205.txt; fi; done; echo ALL
