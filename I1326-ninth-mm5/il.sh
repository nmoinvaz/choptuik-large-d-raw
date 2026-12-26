cd /Users/nathan/Source/choptuik-1326n9/solver/inner_conv; F="-O3 -mcpu=native -std=c++17 -I/opt/homebrew/include -L/opt/homebrew/lib ladder_newton_n.cpp -lmpfr -lgmp"
nice -n 10 clang++ -DFL=4 -DIL=6 $F -o /Users/nathan/Source/out-1326n9/bin/e6 || exit 1
cd /Users/nathan/Source/out-1326n9/chk; X=/Users/nathan/Source/out-1326n9/raw/I1326-ninth-mm5/newton/low/w4/s4_D314.812_M17_J130_a0.07.txt
for b in ladder_newton_e ladder_newton_e3 e6 ladder_newton_e8; do nice -n 10 /Users/nathan/Source/out-1326n9/bin/$b $X il_$b.txt 500 0 4 20 > il_$b.log 2>&1; echo "$b rc $?"; sed 's/eliminations over [0-9]* decades, [0-9.]* s/elim/; s/  [0-9]* elim / /' il_$b.log | cut -c1-200; done
