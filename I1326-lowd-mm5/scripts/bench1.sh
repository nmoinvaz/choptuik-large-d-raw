# bench1.sh: the same solve (solution 3, D 12, M 41, J 290 -> 330) with fewer words
cd ~/Source/out-lowd; export PATH=/opt/homebrew/bin:$PATH; L=bench1.log; date -u +%T > $L
C="clang++ -O3 -mcpu=native -std=c++17 -I/opt/homebrew/include -L/opt/homebrew/lib ladder_newton_n.cpp -lmpfr -lgmp"
b() { T=$1; shift; $C "$@" -o bin_$T >> $L 2>&1 || echo "build $T failed" >> $L; }
b base; b f2i1 -DFL=2 -DIL=1 -DGROW=24; b f3i1 -DFL=3 -DIL=1 -DGROW=24; b f2i2 -DFL=2 -DIL=2 -DGROW=60
for T in base f2i1 f3i1 f2i2; do nice -n 8 ./bin_$T s3_12.in s3_12_$T.txt 10 0 2 20 > b_$T.log 2>&1; echo "$T rc $? $(date -u +%T)" >> $L; done
echo END >> $L
