cd ~/Source/out-rtC; X=./rtshoot_big; export RAYON_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
mkdir -p big; (cd big; base64 -d ../src15.b64 | tar xzf - 2>/dev/null; cd shoot; sha1sum src/main.rs; export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3; cargo build --profile quick -j 3 2>&1 | tail -1; date -u)
cp big/shoot/target/quick/rtshoot rtshoot_big || exit 1
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
P="$HOME/Source/choptuik-1157/.venv/bin/python py/solver/rt/rt_shoot_modes.py"
a=s2_d12_M32
m s2/$a.rts --beyn=0.52,0.25,0.32,0.5,64,24 --out=bey/a_$a.bin
$P zeros s2/$a.rts bey/a_$a.bin --im=-0.02,0.6 --out=bey/v_$a.bin
m s2/$a.rts --vectors=bey/v_$a.bin --refine=2 --out=bey/r_$a.bin > bey/r_$a.log 2>&1; cat bey/r_$a.log
$P kinds 2 s2/$a.rts bey/r_$a.bin bey/r_$a.log --csv=d12.csv
b=s2_d12_M48
$P lift s2/$a.rts bey/r_$a.bin s2/$b.rts bey/l_$b.bin
m s2/$b.rts --vectors=bey/l_$b.bin --refine=2 --out=bey/r_$b.bin > bey/r_$b.log 2>&1; cat bey/r_$b.log
$P kinds 2 s2/$b.rts bey/r_$b.bin bey/r_$b.log --csv=d12.csv
echo "d12e done $(date -u)"
