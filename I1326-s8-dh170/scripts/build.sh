#!/bin/bash
# ladder_newton_n.cpp (e6704cab8) in three integer widths; headers from the gmpy2 wheel, libraries from /usr/lib64
S=/home/nathan/Source/choptuik-1326s8/solver/inner_conv/ladder_newton_n.cpp
I=/home/nathan/Source/venv-1326s5/lib/python3.14/site-packages/gmpy2
B=/home/nathan/Source/out-1326s8/bin
for v in "e 4 2" "e3 5 3" "e8 6 4"; do set -- $v
  nice -n 12 g++ -O3 -march=native -std=c++17 -pthread -DFL=$2 -DIL=$3 -I$I -o $B/ladder_newton_$1 $S /usr/lib64/libgmp.so.10 /usr/lib64/libmpfr.so.6 || exit 1
done
