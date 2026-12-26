cd /Users/nathan/Source/choptuik-1326n9/solver/inner_conv; F="-O3 -mcpu=native -std=c++17 -I/opt/homebrew/include -L/opt/homebrew/lib ladder_newton_n.cpp -lmpfr -lgmp"; B=/Users/nathan/Source/out-1326n9/bin
for c in "ladder_newton_e 4 2" "ladder_newton_e3 4 3" "ladder_newton_e8 6 4"; do set -- $c; nice -n 10 clang++ -DFL=$2 -DIL=$3 $F -o $B/$1.new && mv $B/$1.new $B/$1; echo $1 $?; done
