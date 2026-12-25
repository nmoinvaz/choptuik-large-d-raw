mkdir -p ~/Source/out-rtC/code2 && cd ~/Source/out-rtC && base64 -d src2.b64 | tar xzf - -C code2 2>/dev/null
cd code2/shoot && export PATH=$HOME/.cargo/bin:$PATH RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=2
date -u > ../../build2.log
nice -n 10 cargo build --profile quick -j 2 >> ../../build2.log 2>&1; echo "build rc $?" >> ../../build2.log; date -u >> ../../build2.log
