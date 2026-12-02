#!/bin/bash
# #1143 on dh370 (coordinator, 2026-12-02): hp on multishoot 5.1.0, multisolver 0.3.1, multidouble 6.4.0 (wip/hp-adopt-md6, #1143),
# native build (-C target-cpu=native, release-dev, feature python, --locked), then AGENTS.md's bit-identity checks
# against the stored references in ~/Source/i1119/refs (#1137's): ref at M 48/64/80, scaled, jets, and the jets
# control --mutate=kappa, which must fail. Recipe of ~/Source/i1119/build_pr_370.sh and bits_pr_370.sh. Everything
# under ~/Source/i1141; output in raw/, one log per command and its exit in raw/exits.txt.
{
set -u
R=$HOME/Source/i1143; O=$R/raw; REF=$HOME/Source/i1119/refs
PY=$HOME/Source/i1119/venv/bin/python; MAT=$HOME/Source/i1119/venv/bin/maturin
mkdir -p $O $R/dist $R/site $R/site_md6
t() { date -u '+%F %H:%M:%S'; }
echo "start $(t)" > $O/exits.txt
[ -d $R/hp_adopt ] || git clone -q --depth 1 --branch wip/hp-adopt-md6 git@github.com:nmoinvaz/choptuik-large-d.git $R/hp_adopt \
  || { echo "clone failed $(t)" >> $O/exits.txt; exit 2; }
W=$R/hp_adopt/hp
grep -q '^multidouble = "=6.4.0"' $W/Cargo.toml || { echo "pin is not 6.4.0" >> $O/exits.txt; exit 2; }
echo "commit $(git -C $R/hp_adopt rev-parse --short=8 HEAD)" >> $O/exits.txt
export CARGO_BUILD_JOBS=4 RUSTFLAGS="-C target-cpu=native" CARGO_INCREMENTAL=0 CARGO_TARGET_DIR=$R/target PYO3_PYTHON=$PY
cd $W || exit 2
/usr/bin/time -v -o $O/build_time.txt nice -n 10 $MAT build --profile release-dev --features python --locked -i $PY --out $R/dist \
  > $O/build.log 2>&1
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
