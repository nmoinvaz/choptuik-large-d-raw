cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
wait-arriba log --pattern "^done" --existing new/mat48.txt
/bin/bash small.sh a4 6 7 > new/small48.txt 2>&1
/bin/bash small.sh a4_96 3 7 > new/small96.txt 2>&1
rm -rf new/shoot/src
cp -r new2src/shoot/src new2src/shoot/examples new2src/shoot/Cargo.toml new2src/shoot/Cargo.lock new/shoot/
touch new/shoot/src/*.rs new/shoot/examples/*.rs
/bin/bash build.sh new quick
grep -q "build rc 0" new/build.log || exit 1
/bin/bash jk.sh "states/rt1_D3.05_M48.rts states/rt1_D3.05_M64.rts out/n96.rts" "40 80;32 60;28 50;24 40;20 32" > new/jk1.txt 2>&1
echo done >> new/jk1.txt
