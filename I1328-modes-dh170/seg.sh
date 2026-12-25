cd ~/Source/out-rtC
while systemctl --user -q is-active rtc-d8c || systemctl --user -q is-active rtc-after8; do sleep 3; done
cd shoot; base64 -d ../src14.b64 | tar xzf - --strip-components=1 2>/dev/null; touch src/main.rs; sha1sum src/main.rs src/stair.rs; grep -c "by segment" src/main.rs
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3 RAYON_NUM_THREADS=3; cargo build --profile quick -j 3 2>&1 | tail -1
cd ..; cp shoot/target/quick/rtshoot rtshoot_seg
for m in 16 24; do ./rtshoot_seg modes got/d4_M$m.rts --vectors=bey/r_d4_M$m.bin; done
echo "seg done $(date -u)"
