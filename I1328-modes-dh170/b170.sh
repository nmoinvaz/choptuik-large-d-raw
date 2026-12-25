mkdir -p ~/Source/out-rtC/shoot && cd ~/Source/out-rtC && base64 -d src.b64 | tar xzf - -C shoot 2>/dev/null
cd shoot && export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3
date -u > ../build.log; nice -n 10 cargo build --profile quick -j 3 >> ../build.log 2>&1; echo "build rc $?" >> ../build.log; date -u >> ../build.log
