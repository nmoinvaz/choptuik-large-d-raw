cd ~/Source/out-rtC
(cd code2/shoot; base64 -d ../../src15.b64 | tar xzf - --strip-components=1 2>/dev/null; touch src/main.rs; sha1sum src/main.rs src/stair.rs; export RUSTFLAGS="-C target-cpu=x86-64-v3"; cargo build --profile quick -j 3 2>&1 | tail -1; date -u)
cp code2/shoot/target/quick/rtshoot rtshoot_ref; X=./rtshoot_ref; export RAYON_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
P="$PY py/solver/rt/rt_shoot_modes.py"
for d in s1_d3003 s1_d305; do
a=${d}_M32; b=${d}_M48
if [ ! -f bey/v_$a.bin ]; then
m near/$a.rts --beyn=1.15,0.25,1.4,0.55,84,40 --out=bey/a_$a.bin
$P zeros near/$a.rts bey/a_$a.bin --im=-0.02,0.6 --out=bey/v_$a.bin
fi
m near/$a.rts --vectors=bey/v_$a.bin --refine=2 --out=bey/r_$a.bin > bey/r_$a.log 2>&1; cat bey/r_$a.log
$P kinds 1 near/$a.rts bey/r_$a.bin bey/r_$a.log
$P lift near/$a.rts bey/r_$a.bin near/$b.rts bey/l_$b.bin --real=-0.05
m near/$b.rts --vectors=bey/l_$b.bin --refine=2 --out=bey/r_$b.bin > bey/r_$b.log 2>&1; cat bey/r_$b.log
$P kinds 1 near/$b.rts bey/r_$b.bin bey/r_$b.log
m near/$a.rts --box=0.05,2.5,-0.02,0.52
done
for d in s1_d3003 s1_d305; do m near/${d}_M48.rts --box=0.05,2.5,-0.02,0.52; done
echo "near4 done $(date -u)"
