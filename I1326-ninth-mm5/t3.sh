cd /Users/nathan/Source/choptuik-1326n9/solver/inner_conv; F="-O3 -mcpu=native -std=c++17 -I/opt/homebrew/include -L/opt/homebrew/lib ladder_newton_n.cpp -lmpfr -lgmp"
nice -n 10 clang++ -DFL=4 -DIL=3 $F -o /Users/nathan/Source/out-1326n9/bin/e3 || exit 1
cd /Users/nathan/Source/out-1326n9/chk; X=/Users/nathan/Source/out-1326n9/raw/I1326-ninth-mm5/newton/s/low/w4/s4_Dinf_M17_J130_a0.07.txt
source /Users/nathan/Source/out-1326n9/nenv.sh >/dev/null; cd /Users/nathan/Source/out-1326n9/chk; PYTHONPATH=/Users/nathan/Source/choptuik-1326n9/solver/inner_conv $P - <<'PY'
import ladder_low as W
g = W.shape(W.load("/Users/nathan/Source/out-1326n9/raw/I1326-ninth-mm5/newton/low/w4/s4_Dinf_M17_J130_a0.07.txt"), 33, 130, 0.07)
W.L.write("t.in", 33, 130, 0.07, g["w"], g["Y"], g["Z"])
PY
for b in ladder_newton_e e3 ladder_newton_e8; do /usr/bin/time -p nice -n 10 /Users/nathan/Source/out-1326n9/bin/$b t.in t_$b.txt 0 0 1 20 > t_$b.log 2>&1; echo "$b rc $?"; grep -c '^it' t_$b.log; grep -v '^it [1-9]' t_$b.log | cut -c1-200; done
