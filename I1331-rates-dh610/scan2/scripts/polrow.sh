#!/bin/bash
# polrow.sh BEFORE AFTER D M : appends a row to polish.csv with max|F| and Delta of both states
cd /home/nathan/Source/out-1331rates
[ -f polish.csv ] || echo "D,M,before,after,maxF_before,maxF_after,Delta_before,Delta_after" > polish.csv
g() { target/quick/rtshoot resid $1 2>&1 | grep -m1 'max|F|' | sed -E 's/.*max\|F\| ([0-9.e+-]+); Delta ([0-9.]+).*/\1 \2/'; }
read fb db <<< "$(g $1)"; read fa da <<< "$(g $2)"
echo "$3,$4,$1,$2,$fb,$fa,$db,$da" >> polish.csv
