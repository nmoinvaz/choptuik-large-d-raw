cd ~/Source/out-rtC
wait-arriba log --existing --pattern "^build rc" build7.log
grep -q "^build rc 0" build7.log || exit 1
cp code2/shoot/target/quick/rtshoot rtshoot_two; strip rtshoot_two; xz -T3 -6 -k -f rtshoot_two; sha256sum rtshoot_two.xz
sed "s#X=./rtshoot_fix#X=./rtshoot_two#" queue8.sh > queue9.sh
bash queue9.sh
