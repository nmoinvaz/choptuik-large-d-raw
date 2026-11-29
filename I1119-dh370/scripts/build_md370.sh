#!/bin/bash
# the multidouble Python package (5.1.0 at A, 1613695a) for dh370: site_md for hp's python modules (octo_corrector imports it).
R=$HOME/Source/i1119
PY=$R/venv/bin/python
export CARGO_BUILD_JOBS=4 RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$R/target_md PYO3_PYTHON=$PY
mkdir -p $R/dist_md $R/site_md
cd $R/md_A/python
nice -n 10 $R/venv/bin/maturin build --release -i $PY --out $R/dist_md > $R/raw/build_md.log 2>&1 || exit $?
$PY -m zipfile -e "$(ls -t $R/dist_md/multidouble-*.whl | head -1)" $R/site_md/
PYTHONPATH=$R/site_md $PY -c "import multidouble; print(multidouble.__file__, multidouble.isa())" > $R/raw/build_md.site.txt 2>&1
echo done > $R/raw/build_md_done.txt
