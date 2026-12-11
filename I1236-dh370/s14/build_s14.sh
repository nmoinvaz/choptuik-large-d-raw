#!/bin/bash
# release build of wip/i1236 (columns_c, factor_cols_c) into venv-s13, the recipe of the bump213 build
OUT=$HOME/Source/i1236-raw-stage/I1236-dh370/s13
mkdir -p $OUT
[ -x $HOME/Source/venv-s13/bin/python ] || python3.14 -m venv $HOME/Source/venv-s13
export VIRTUAL_ENV=$HOME/Source/venv-s13 PATH=$HOME/Source/venv-s13/bin:$HOME/.cargo/bin:$PATH
$VIRTUAL_ENV/bin/python -m pip install -q maturin==1.16.0 mpmath==1.3.0 numpy==2.5.4 python-flint==0.9.0 scipy==1.18.1 sympy==1.14.0 || exit 3
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_BUILD_JOBS=2
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd $HOME/Source/choptuik-1236/hp
date -u '+start %F %R'
/usr/bin/time -v taskset -c 10,11 ./build.sh
echo "exit $?"
date -u '+end %F %R'
touch $HOME/Source/i1236-dh370-work/build_s14.done
