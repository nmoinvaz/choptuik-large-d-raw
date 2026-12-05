#!/bin/bash
# #1169 on arm64 macOS (mm5), second pass: the first pass built hp but build.sh's pip install failed (uv venvs have no pip).
# Adds pip to the same venv, reruns build.sh (cargo's cache makes it quick), then the four bit checks and their controls.
{
export PATH=/opt/homebrew/bin:$HOME/.cargo/bin:$HOME/.local/bin:$PATH
O=$HOME/Source/i1169-arm; W=$HOME/Source/choptuik-i1169arm
echo "start2 $(date -u '+%F %T') UTC"
cd $W && echo "code $(git rev-parse --short=8 HEAD)" && . $O/venv/bin/activate && uv pip install -q pip || exit 1
cd hp && /usr/bin/time -l env CARGO_PROFILE_RELEASE_STRIP=false nice -n 10 bash build.sh > $O/build2.log 2>&1; echo "build2 rc $? $(date -u '+%T')"
grep -E 'maximum resident|real' $O/build2.log | tail -2
python -c "import hpkernel; print('hpkernel', hpkernel.__file__)"; grep -A1 'name = "multidouble"' Cargo.lock | tail -1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
c() { n=$1; want=$2; shift 2; nice -n 10 python highm_check.py "$@" > $O/$n.log 2>&1; r=$?; echo "$n rc $r (want $want) $(date -u '+%T'): $(tail -1 $O/$n.log | cut -c1-160)"; }
c ref 0 ref --compare=$O/ref/I1169-dh370/ref_md690/ref_md690.json --Ms=8,16,32,48,64,80,96,128
c scaled 0 scaled --compare=$O/ref/T81/scaled_main.json
c lu 0 lu --inputs=$O/ref/I1169-dh170/jets_md680/jets_md680.json --compare=$O/ref/I1169-dh170/lu/lu_md680.json
c lu_norefine 1 lu --inputs=$O/ref/I1169-dh170/jets_md680/jets_md680.json --compare=$O/ref/I1169-dh170/lu/lu_md680.json --mutate=norefine --Ms=32
c jets 0 jets --compare=$O/ref/I1169-dh170/jets_md680/jets_md680.json
c jets_kappa 1 jets --compare=$O/ref/I1169-dh170/jets_md680/jets_md680.json --mutate=kappa
echo "i1169arm done $(date -u '+%F %T') UTC"
exit
}
