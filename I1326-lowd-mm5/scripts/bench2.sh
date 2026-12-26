# bench2.sh: the same solve in double-double
cd ~/Source/out-lowd; export PATH=/opt/homebrew/bin:$PATH; L=bench2.log; date -u +%T > $L
C="clang++ -O3 -mcpu=native -std=c++17 -I/opt/homebrew/include -L/opt/homebrew/lib ladder_newton_n.cpp -lmpfr -lgmp"
$C -DDDNUM -o bin_dd >> $L 2>&1; $C -DFL=2 -DIL=1 -DGROW=24 -o bin_f2i1 >> $L 2>&1; $C -DFL=2 -DIL=2 -DGROW=60 -o bin_f2i2 >> $L 2>&1; $C -o bin_base >> $L 2>&1
nice -n 8 ./bin_dd s3_12.in s3_12_dd.txt 10 0 2 20 > b_dd.log 2>&1; echo "dd rc $? $(date -u +%T)" >> $L
echo END >> $L
