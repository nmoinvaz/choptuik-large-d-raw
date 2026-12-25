cd ~/Source/out-rtA
/bin/bash jk2.sh "states/rt1_D3.05_M48.rts states/rt1_D3.05_M64.rts out/n96.rts" "40 80;32 60;28 50;24 40;20 32" > new/jk1.txt 2>&1
echo done >> new/jk1.txt
cp -r new2src/shoot/src new2src/shoot/examples new2src/shoot/Cargo.toml new2src/shoot/Cargo.lock new/shoot/
touch new/shoot/src/*.rs new/shoot/examples/*.rs
/bin/bash build2.sh new quick --features large-sizes --bins
grep -q "build rc 0" new/build.log || exit 1
/bin/bash walks2.sh 48 "" 0.0025 3.0325 > new/walk48a.txt 2>&1
/bin/bash walks2.sh 48 "" 0.005 3.02 > new/walk48b.txt 2>&1
/bin/bash walks2.sh 96 "0.05,0.15,0.28,0.42,0.56,0.7,0.82,0.91" 0.0025 3.035 > new/walk96a.txt 2>&1
/bin/bash walks2.sh 96 "0.05,0.15,0.28,0.42,0.56,0.7,0.82,0.91" 0.005 3.025 > new/walk96b.txt 2>&1
echo done >> new/walk96b.txt
