#!/bin/bash
# hp from main 1a0cce9f, low-memory profile (t5 m466), native target-cpu through build.sh
export PATH=/usr/bin:/bin:/mingw64/bin:$PATH
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-i1274
export PATH=/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export PATH=$PATH:/c/Users/nathan/.cargo/bin
export CARGO_BUILD_JOBS=1
export CARGO_PROFILE_RELEASE_LTO=false
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
cd /c/Users/nathan/Source/choptuik-i1274
bash hp/build.sh
