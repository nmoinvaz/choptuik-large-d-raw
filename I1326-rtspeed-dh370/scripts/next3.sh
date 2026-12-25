cd ~/Source/out-rtA
wait-arriba log --pattern "^done" --existing new/jk1.txt
cp -r new2src/shoot/src new2src/shoot/examples new2src/shoot/Cargo.toml new2src/shoot/Cargo.lock new/shoot/
touch new/shoot/src/*.rs new/shoot/examples/*.rs
/bin/bash build.sh new quick --features large-sizes --bins
grep -q "build rc 0" new/build.log || exit 1
/bin/bash walks.sh 48 "" 0.0025 3.0325 > new/walk48a.txt 2>&1
/bin/bash walks.sh 48 "" 0.005 3.02 > new/walk48b.txt 2>&1
/bin/bash walks.sh 96 "0.05,0.15,0.28,0.42,0.56,0.7,0.82,0.91" 0.0025 3.035 > new/walk96a.txt 2>&1
/bin/bash walks.sh 96 "0.05,0.15,0.28,0.42,0.56,0.7,0.82,0.91" 0.005 3.025 > new/walk96b.txt 2>&1
echo done >> new/walk96b.txt
