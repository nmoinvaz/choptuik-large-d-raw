cd ~/Source/out-rtC; export RAYON_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
P="$HOME/Source/choptuik-1157/.venv/bin/python py/solver/rt/rt_shoot_modes.py"
for m in 24; do for c in 0 0.25 0.5; do n=s2_d8_M$m
[ -f bey/w_${n}_$c.bin ] || continue
./rtshoot_ref modes s2/$n.rts --vectors=bey/w_${n}_$c.bin --refine=1 --out=bey/x_${n}_$c.bin > bey/x_${n}_$c.log 2>&1
$P kinds 2 s2/$n.rts bey/x_${n}_$c.bin bey/x_${n}_$c.log --csv=d8low.csv
done; done
echo "low done $(date -u)"
cd ~/Source/out-rtC; export RAYON_NUM_THREADS=3
./rtshoot_ref modes s2/s2_d8_M24.rts --vectors=bey/r_s2_d8_M24.bin --refine=3 --out=bey/r2_s2_d8_M24.bin
cd shoot; base64 -d ../src14.b64 | tar xzf - --strip-components=1 2>/dev/null; touch src/main.rs; sha1sum src/main.rs src/stair.rs; grep -c "by segment" src/main.rs
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3; cargo build --profile quick -j 3 2>&1 | tail -1
cd ..; cp shoot/target/quick/rtshoot rtshoot_seg
for m in 16 24; do ./rtshoot_seg modes got/d4_M$m.rts --vectors=bey/r_d4_M$m.bin; done
echo "seg done $(date -u)"
