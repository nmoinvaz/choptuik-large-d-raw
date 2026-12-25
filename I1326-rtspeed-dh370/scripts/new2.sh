cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
wait-arriba log --pattern "^rc " --existing new/bench48.txt
cp -r new2src/shoot/src new2src/shoot/examples new2src/shoot/Cargo.toml new2src/shoot/Cargo.lock new/shoot/
touch new/shoot/src/*.rs new/shoot/examples/*.rs
/bin/bash build.sh new quick
