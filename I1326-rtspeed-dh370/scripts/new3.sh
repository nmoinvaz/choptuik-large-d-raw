cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
/bin/bash pair.sh a4 "base new" > new/pair48.txt 2>&1
cp -r new2src/shoot/src new2src/shoot/examples new2src/shoot/Cargo.toml new2src/shoot/Cargo.lock new/shoot/
touch new/shoot/src/*.rs new/shoot/examples/*.rs
/bin/bash build.sh new quick
/bin/bash solves.sh "rt1_D3.05_M48 rt1_D3.05_M64" > new/solves1.txt 2>&1
