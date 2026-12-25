cd ~/Source/out-rtC/shoot; base64 -d ../src12.b64 | tar xzf - 2>/dev/null; touch src/main.rs; sha1sum src/main.rs src/stair.rs
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3; date -u; cargo build --profile quick -j 3 2>&1 | tail -1; date -u
cd ..; cp shoot/target/quick/rtshoot rtshoot_bey; X=./rtshoot_bey; export RAYON_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
z() { OPENBLAS_NUM_THREADS=3 ~/Source/choptuik-1157/.venv/bin/python py/solver/rt/rt_shoot_modes.py zeros "$@"; }
m got/d4_M16.rts --box=0.085,0.125,0.48,0.52 --trend=1 > pole_d4_M16.log 2>&1; cat pole_d4_M16.log
for m in 16 24; do
m got/d4_M$m.rts --beyn=0.45,0.25,0.85,0.55,64,24 --out=bey/a_d4_M$m.bin
z got/d4_M$m.rts bey/a_d4_M$m.bin --im=-0.3,0.8 --out=bey/v_d4_M$m.bin
m got/d4_M$m.rts --vectors=bey/v_d4_M$m.bin
done
m got/d4_M32_coef.rts --rates=0.17,0.73 --mutate=coef
m got/d4_M32.rts --beyn=0.45,0.25,0.85,0.55,48,24 --out=bey/a_d4_M32.bin
z got/d4_M32.rts bey/a_d4_M32.bin --im=-0.3,0.8 --out=bey/v_d4_M32.bin
m got/d4_M32.rts --vectors=bey/v_d4_M32.bin
echo "bey2 done $(date -u)"
