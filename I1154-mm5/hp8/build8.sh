#!/bin/bash
# #1154 amendment 6 (c) on mm5: hp from wip/i1154-xi aefece8b (hp/ identical to main 9a4ae83d's), native release-dev build
# (the recipe macm3's #1145 bit checks passed with), into its own site folder; multidouble's Python package at
# hp/pyproject.toml's commit beside it. Nothing in venv-314 changes.
{
set -u
export PATH=$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
R=$HOME/Source/i1154c; W=$HOME/Source/choptuik-i1154
PY=$HOME/venv-314/bin/python; MAT=$HOME/venv-314/bin/maturin
mkdir -p $R/dist $R/site $R/site_md $R/logs
t() { date -u '+%F %H:%M:%S'; }
echo "start $(t)" > $R/logs/build_exits.txt
git -C $W fetch -q origin wip/i1154-xi && git -C $W checkout -q --detach aefece8b || { echo "checkout failed" >> $R/logs/build_exits.txt; exit 2; }
echo "commit $(git -C $W rev-parse --short=8 HEAD)" >> $R/logs/build_exits.txt
export CARGO_BUILD_JOBS=2 RUSTFLAGS="-C target-cpu=native" CARGO_INCREMENTAL=0 CARGO_TARGET_DIR=$R/target PYO3_PYTHON=$PY
cd $W/hp || exit 2
nice -n 10 $MAT build --profile release-dev --features python --locked -i $PY --out $R/dist > $R/logs/build.log 2>&1
rc=$?; echo "build exit $rc $(t)" >> $R/logs/build_exits.txt; [ $rc = 0 ] || exit $rc
$PY -m zipfile -e "$(ls -t $R/dist/hpkernel-*.whl | head -1)" $R/site/ && cp $W/hp/python/hpkernel/__init__.py $W/hp/python/hpkernel/driver.py $R/site/hpkernel/
MD=$(sed -n 's/.*"\(multidouble @ [^"]*\)".*/\1/p' $W/hp/pyproject.toml)
nice -n 10 $PY -m pip install -q --no-deps --target $R/site_md "$MD" > $R/logs/md_install.log 2>&1
echo "multidouble python install exit $? ($MD) $(t)" >> $R/logs/build_exits.txt
PYTHONPATH=$R/site:$R/site_md $PY -c "import hpkernel, multidouble; print(hpkernel.__file__, hpkernel.isa(), multidouble.__file__, multidouble.isa())" > $R/logs/site.txt 2>&1
strings $R/site/hpkernel/_hpkernel*.so | grep -oE "multidouble-[0-9.]+|multishoot-[0-9.]+|multisolver-[0-9.]+" | sort -u >> $R/logs/site.txt
echo "end $(t)" >> $R/logs/build_exits.txt
exit 0
}
