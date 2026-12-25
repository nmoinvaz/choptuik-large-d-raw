J=4 ./build.sh z || exit 1
cd ~/Source/choptuik-1328d/solver/rt/shoot
( export PATH=$HOME/.cargo/bin:$PATH RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$HOME/Source/out-1328d/target-main RAYON_NUM_THREADS=1; nice -n 10 cargo test --test cli -j 4 --features few-sizes -- --test-threads=4 ) > ~/Source/out-1328d/log/test_z.log 2>&1; echo "tests rc $?"
cd ~/Source/out-1328d
export L=1e-14,1e-18,1e-22,1e-30,1e-36,1e-40,1e-44,1e-48,1e-20 X=--inner=1e-20
./cut.sh z d100_mapped_qd st/d100_dd.rts st/d100_mapped_qd.rts --prec=q --chord=1e-20 --weak=80 --iter=6 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=1e-10,$L $X --dirs=log/dirs_d100_mapped.csv
./checks3.sh z n 100 p 24 0 48
export L=1e-14,1e-18,1e-22,1e-30,1e-36,1e-20
./checks3.sh z n 20.043653 p
./cut.sh z n_20.043653_m_qd st/n_20.043653_p_dd.rts st/n_20.043653_m_qd.rts --prec=q --chord=1e-20 --weak=80 --iter=6 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=1e-14,1e-18,1e-22 --mutate=strong
for d in 4 6 10; do ./cut.sh z reg_${d}_qd st/g$d.rts st/reg_$d.rts --prec=q --weak=80 --iter=6 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=1e-20; done
