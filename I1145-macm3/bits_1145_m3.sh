#!/bin/bash
# #1145 on macm3 (coordinator, 2026-12-02): main 785a06e0 (the far-point hp line merged) on ARM (NEON), native build
# (-C target-cpu=native, release-dev, feature python, --locked), then AGENTS.md's bit-identity checks against the stored
# references (#1137's, copied from dh370 ~/Source/i1119/refs, sha256 checked): ref at M 48/64/80, scaled, jets, and the
# jets control --mutate=kappa, which must fail. Recipe of I1141-dh370. Output in ~/Source/i1145/raw.
{
set -u
export PATH=$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
R=$HOME/Source/i1145; O=$R/raw; REF=$R/refs
PY=$HOME/Source/choptuik-large-d/.venv/bin/python; MAT=$HOME/Source/choptuik-large-d/.venv/bin/maturin
mkdir -p $O $R/dist $R/site $R/site_md6
t() { date -u '+%F %H:%M:%S'; }
echo "start $(t)" > $O/exits.txt
[ -d $R/hp_main ] || git clone -q --depth 20 https://github.com/nmoinvaz/choptuik-large-d.git $R/hp_main || { echo "clone failed" >> $O/exits.txt; exit 2; }
git -C $R/hp_main checkout -q 785a06e0 || { echo "no 785a06e0" >> $O/exits.txt; exit 2; }
echo "commit $(git -C $R/hp_main rev-parse --short=8 HEAD)" >> $O/exits.txt
W=$R/hp_main/hp
export CARGO_BUILD_JOBS=4 RUSTFLAGS="-C target-cpu=native" CARGO_INCREMENTAL=0 CARGO_TARGET_DIR=$R/target PYO3_PYTHON=$PY
cd $W || exit 2
nice -n 10 $MAT build --profile release-dev --features python --locked -i $PY --out $R/dist > $O/build.log 2>&1
rc=$?; echo "build exit $rc $(t)" >> $O/exits.txt; [ $rc = 0 ] || exit $rc
$PY -m zipfile -e "$(ls -t $R/dist/hpkernel-*.whl | head -1)" $R/site/ && cp $W/python/hpkernel/__init__.py $W/python/hpkernel/driver.py $R/site/hpkernel/
nice -n 10 $PY -m pip install -q --no-deps --target $R/site_md6 \
  "multidouble @ git+https://github.com/nmoinvaz/multidouble@372709037a16909a23686d0f53b80f43eb550147#subdirectory=python" > $O/md6_install.log 2>&1
echo "multidouble python install exit $? $(t)" >> $O/exits.txt
export PYTHONPATH=$R/site:$R/site_md6 RAYON_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1
$PY -c "import hpkernel, multidouble; print(hpkernel.__file__, hpkernel.isa(), multidouble.__file__, multidouble.isa())" > $O/site.txt 2>&1
run() { name=$1; shift; echo "start $name $(t)" >> $O/exits.txt; nice -n 10 "$@" > "$O/$name.log" 2>&1; echo "$name exit $? $(t)" >> $O/exits.txt; }
run highm_ref $PY -X utf8 highm_check.py ref --compare=$REF/ref_main.json --Ms=48,64,80 --threads=4
run highm_scaled $PY -X utf8 highm_check.py scaled --compare=$REF/scaled_main.json
run highm_jets $PY -X utf8 highm_check.py jets --compare=$REF/jets_inputs.json
run highm_jets_kappa $PY -X utf8 highm_check.py jets --compare=$REF/jets_inputs.json --mutate=kappa
echo "done $(t)" >> $O/exits.txt
exit 0
}
