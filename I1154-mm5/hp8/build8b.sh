#!/bin/bash
# #1154 amendment 6 (c) on mm5: after the before build (build8.sh, aefece8b) ends, build wip/i1154-xi 6415a52e (form S's
# fs_sizes with Ctx<1>, M 8) the same way into site_m8, beside the before build's site. Same target dir: only hpkernel
# is recompiled.
{
set -u
export PATH=$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
R=$HOME/Source/i1154c; W=$HOME/Source/choptuik-i1154
PY=$HOME/venv-314/bin/python; MAT=$HOME/venv-314/bin/maturin
t() { date -u '+%F %H:%M:%S'; }
while ! grep -q "^end\|exit [1-9]" $R/logs/build_exits.txt; do sleep 30; done
grep -q "^end" $R/logs/build_exits.txt || { echo "before build failed; after build not started $(t)" > $R/logs/build8b_exits.txt; exit 2; }
mkdir -p $R/dist_m8 $R/site_m8
echo "start $(t)" > $R/logs/build8b_exits.txt
git -C $W fetch -q origin wip/i1154-xi && git -C $W checkout -q --detach 6415a52e || { echo "checkout failed" >> $R/logs/build8b_exits.txt; exit 2; }
echo "commit $(git -C $W rev-parse --short=8 HEAD)" >> $R/logs/build8b_exits.txt
export CARGO_BUILD_JOBS=2 RUSTFLAGS="-C target-cpu=native" CARGO_INCREMENTAL=0 CARGO_TARGET_DIR=$R/target PYO3_PYTHON=$PY \
  CARGO_PROFILE_RELEASE_STRIP=false
cd $W/hp || exit 2
nice -n 10 $MAT build --profile release-dev --features python --locked -i $PY --out $R/dist_m8 > $R/logs/build8b.log 2>&1
rc=$?; echo "build exit $rc $(t)" >> $R/logs/build8b_exits.txt; [ $rc = 0 ] || exit $rc
$PY -m zipfile -e "$(ls -t $R/dist_m8/hpkernel-*.whl | head -1)" $R/site_m8/ && cp $W/hp/python/hpkernel/__init__.py $W/hp/python/hpkernel/driver.py $R/site_m8/hpkernel/
PYTHONPATH=$R/site_m8:$R/site_md $PY -c "import hpkernel, multidouble; print(hpkernel.__file__, hpkernel.isa(), multidouble.__file__, multidouble.isa())" > $R/logs/site_m8.txt 2>&1
strings $R/site_m8/hpkernel/_hpkernel*.so | grep -oE "multidouble-[0-9.]+|multishoot-[0-9.]+|multisolver-[0-9.]+" | sort -u >> $R/logs/site_m8.txt
for so in $R/site/hpkernel/_hpkernel*.so $R/site_m8/hpkernel/_hpkernel*.so; do otool -l "$so" | grep -A5 LC_SYMTAB | grep stroff >> $R/logs/site_m8.txt; done
echo "end $(t)" >> $R/logs/build8b_exits.txt
exit 0
}
