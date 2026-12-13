#!/bin/bash
source ~/Source/venv-1274/bin/activate
cd ~/Source/choptuik-1274
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
date -u '+%F %T start'
hp/build.sh
echo "exit $?"; date -u '+%F %T end'
