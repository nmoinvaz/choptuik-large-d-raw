export PATH=$HOME/.cargo/bin:$PATH
export RUSTFLAGS="-C target-cpu=native"
cd /home/nathan/Source/choptuik-1331rates/solver/rt/shoot
date -u +%T
CARGO_TARGET_DIR=/home/nathan/Source/out-1331rates/target nice -n 10 cargo build --locked --profile quick -j 4
echo "exit $?"
date -u +%T
