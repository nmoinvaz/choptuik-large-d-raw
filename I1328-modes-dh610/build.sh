cd ~/Source/out-rtC && base64 -d src.b64 | tar xzf - -C code && base64 -d st.b64 | tar xzf - -C st
cd code/shoot && export PATH=$HOME/.cargo/bin:$PATH RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3
date -u > ../../build.log
nice -n 10 cargo build --profile quick --features all-sizes >> ../../build.log 2>&1; echo "build rc $?" >> ../../build.log; date -u >> ../../build.log
