cd /Users/nathan/Source/choptuik-1326n9/solver/inner_conv; F="-O3 -mcpu=native -std=c++17 -I/opt/homebrew/include -L/opt/homebrew/lib ladder_newton_n.cpp -lmpfr -lgmp"
nice -n 10 clang++ -DFL=4 -DIL=2 $F -o /Users/nathan/Source/out-1326n9/bin/ladder_newton_e; echo $?
nice -n 10 clang++ -DFL=6 -DIL=4 $F -o /Users/nathan/Source/out-1326n9/bin/ladder_newton_e8; echo $?
nice -n 10 clang++ -DFL=4 -DIL=2 -DMUTATE $F -o /Users/nathan/Source/out-1326n9/bin/ladder_newton_e_mut; echo $?
