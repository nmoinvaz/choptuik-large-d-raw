#!/bin/bash
# one line per floor/*.log
cd /Users/nathan/Source/out-1326s4rt || exit 1
echo "D,lapse_top,grid,harmonics_kept,floor,ray_on,ray_off,delta_diff,result,exit"
for f in floor/*.log; do
  awk '
    NR==1 {D=$2; t=$6; g=$8}
    /light-ray equations/ {s=$0; sub(/.*light-ray equations /,"",s); split(s,a," "); ron=a[1]; roff=a[5]; sub(/.*formula minus ours /,"",s); split(s,b,"; "); dd=b[1]; res=b[2]}
    /harmonics to/ {s=$0; sub(/.*harmonics to /,"",s); split(s,c," "); k=c[1]; fl=$NF}
    /past the range/ {res="past lapse range"}
    /^exit/ {x=$2}
    END {print D","t","g","k","fl","ron","roff","dd","res","x}' $f
done | sort -t, -k1,1g -k3,3g -k2,2g
