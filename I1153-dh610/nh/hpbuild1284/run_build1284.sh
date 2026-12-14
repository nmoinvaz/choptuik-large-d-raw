#!/bin/bash
# hp build of main 937cee01c into a new venv, beside a running job (t5, 14 Dec 2026). systemd-run --user --unit=i1284build bash run_build1284.sh
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/hpbuild1284
W=$HOME/Source/choptuik-large-d-1284
V=$HOME/Source/venv-1284
export VIRTUAL_ENV=$V PATH=$V/bin:$HOME/.cargo/bin:$HOME/.local/bin:$PATH
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
exec > $R/build.log 2>&1
echo "$(date -u '+%F %T') UTC build start: $(git -C $W log -1 --format='%H %s')"
echo "cargo $(cargo --version), rustc $(rustc --version), maturin $(maturin --version), python $(python3 -V)"
t0=$(date +%s)
cd $W/hp
/usr/bin/time -v nice -n 19 bash build.sh
rc=$?
t1=$(date +%s)
echo "$(date -u '+%F %T') UTC build exit $rc, wall $((t1 - t0)) s"
cg=/sys/fs/cgroup$(cut -d: -f3 /proc/self/cgroup)
for f in memory.peak memory.max_usage_in_bytes; do [ -r $cg/$f ] && { echo "cgroup $f: $(cat $cg/$f) bytes ($(( $(cat $cg/$f) / 1048576 )) MiB)"; break; }; done
echo "worktree status after the build:"; git -C $W status --short | head -n 5
ls -l $W/hp/dist/*.whl 2>&1 | head -n 3; sha256sum $W/hp/dist/hpkernel-0.1.0-cp314-*.whl 2>&1 | head -n 2
$V/bin/python3 -I -c "import hpkernel, multidouble; print('hpkernel', hpkernel.__file__, hpkernel.isa(), 'multidouble', multidouble.isa())" 2>&1
$V/bin/python3 -m pip list 2>/dev/null | grep -i 'hpkernel\|multidouble'
echo "$(date -u '+%F %T') UTC build end rc $rc"
exit $rc
