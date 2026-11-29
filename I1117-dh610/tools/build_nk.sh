#!/bin/bash
# #1117: wip/i1117-jvp-s (c21ba40d plus jvp_s) on dh610 into hp_nk/, target_nk/, dist_nk/ and site_nk/, the low-memory
# recipe (LTO off, 16 codegen units: site_z's, rebuild_z.sh) with site_z's RUSTFLAGS (target-cpu=native), 2 jobs,
# nice 19, free -g logged every minute to build_nk_mem.log; nothing else in the folder is touched. (The fat-LTO build
# was ended by the OOM killer at a 41 GB peak beside other projects' jobs, 2026-11-28 22:13 UTC.)
# The wheel is unpacked into site_nk (no pip, so the venv's packages stay as they are).
#     build_nk.sh COMMIT    (run under systemd-run --user, with a 3 h cap)
{
W=/home/nathan/Source/choptuik-large-d-1088a
C=$1
set -e
date -u "+start %Y-%m-%d %H:%M:%S UTC"
[ ! -e $W/hp_nk ] && [ ! -e $W/site_nk ] && [ ! -e $W/target_nk ] && [ ! -e $W/dist_nk ] || { echo "a *_nk folder exists"; exit 2; }
T=$(mktemp -d $W/src_nk_XXXX)
curl -sfL https://codeload.github.com/nmoinvaz/choptuik-large-d/tar.gz/$C | tar -xz -C "$T" --strip-components=1
grep -c "FS_MUT_JVP_DELTA" "$T/hp/src/form_s.rs"
mkdir -p $W/hp_nk
cp -r "$T"/hp/. $W/hp_nk/
mkdir -p $HOME/.local/share/Trash/files
mv "$T" $HOME/.local/share/Trash/files/src_nk_$(date +%s)
cd $W/hp_nk
export PATH=$HOME/.cargo/bin:$PATH RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$W/target_nk CARGO_BUILD_JOBS=2
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
( while true; do date -u "+%H:%M:%S $(free -g | awk '/^Mem/ {print "used " $3 " available " $7}')"; sleep 60; done ) \
  >> /home/nathan/Source/choptuik-i1117/build_nk_mem.log 2>&1 &
MEMLOG=$!
trap 'kill $MEMLOG 2>/dev/null' EXIT
nice -n 19 /home/nathan/Source/venv-i1058/bin/maturin build --release -i /home/nathan/Source/venv-i1058/bin/python --out $W/dist_nk
cd $W
mkdir -p site_nk
WHL=$(ls -t dist_nk/hpkernel-*.whl | head -1)
/home/nathan/Source/venv-i1058/bin/python -m zipfile -e "$WHL" site_nk/
cp $W/hp_nk/python/hpkernel/__init__.py $W/hp_nk/python/hpkernel/driver.py site_nk/hpkernel/
PYTHONPATH=$W/site_nk /home/nathan/Source/venv-i1058/bin/python -c "import hpkernel; from hpkernel._hpkernel import Solver; print(hpkernel.__file__, hasattr(Solver, 'jvp_s'))"
date -u "+built %Y-%m-%d %H:%M:%S UTC"
exit
}
