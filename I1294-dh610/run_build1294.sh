#!/bin/bash
# hp build of main 55e8acb2 into a new venv, beside two running jobs (t5's hc m381, 15 Dec 2026). systemd-run --user --unit=i1294build bash run_build1294.sh
set -u
R=$HOME/Source/raw-1274/I1294-dh610
W=$HOME/Source/choptuik-large-d-1294
V=$HOME/Source/venv-1294
export VIRTUAL_ENV=$V PATH=$V/bin:$HOME/.cargo/bin:$HOME/.local/bin:$PATH
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
unset HP_FFT_DMAT
exec > $R/build.log 2>&1
echo "$(date -u '+%F %T') UTC build start: $(git -C $W log -1 --format='%H %s')"
echo "cargo $(cargo --version), rustc $(rustc --version), maturin $(maturin --version), python $(python3 -V), HP_FFT_DMAT=${HP_FFT_DMAT:-unset}"
echo "MemAvailable at start: $(awk '/MemAvailable/ {print int($2/1024)}' /proc/meminfo) MiB, load $(cut -d' ' -f1-3 /proc/loadavg)"
t0=$(date +%s)
cd $W/hp
/usr/bin/time -v nice -n 10 bash build.sh
rc=$?
t1=$(date +%s)
echo "$(date -u '+%F %T') UTC build exit $rc, wall $((t1 - t0)) s"
cg=/sys/fs/cgroup$(cut -d: -f3 /proc/self/cgroup)
for f in memory.peak memory.max_usage_in_bytes; do [ -r $cg/$f ] && { echo "cgroup $f: $(cat $cg/$f) bytes ($(( $(cat $cg/$f) / 1048576 )) MiB)"; break; }; done
echo "worktree status after the build:"; git -C $W status --short | head -n 5
ls -l $W/hp/dist/*.whl 2>&1 | head -n 3; sha256sum $W/hp/dist/hpkernel-0.1.0-cp314-*.whl 2>&1 | head -n 2
$V/bin/python3 -I -c "import hpkernel, multidouble; print('hpkernel', hpkernel.__file__, hpkernel.isa(), 'multidouble', multidouble.isa())" 2>&1
$V/bin/python3 -m pip list 2>/dev/null | grep -i 'hpkernel\|multidouble'
echo "hp/Cargo.lock:"; grep -E '^name = "(multidouble|multishoot|multisolver)"' -A1 $W/hp/Cargo.lock | grep -v '^--'
echo "hp/pyproject.toml's multidouble commit: $(sed -n 's/.*multidouble@\([0-9a-f]*\)#.*/\1/p' $W/hp/pyproject.toml)"
for j in $V/lib/python3.14/site-packages/multidouble-*.dist-info/direct_url.json; do echo "installed package direct_url.json: $(cat $j)"; done
echo "$(date -u '+%F %T') UTC build end rc $rc"
exit $rc
