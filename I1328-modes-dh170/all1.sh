cd ~/Source/out-rtC
for f in d8d d20_n seg_n box24_n; do bash $f.sh > $f.log 2>&1; done
