#!/bin/bash
# #1169 on arm64 macOS (mm5), third pass: the second pass ran lu and jets without the stored inputs file beside the
# jets reference (lu stopped on FileNotFoundError, jets built its own M 32 input). The file is now in place (blob
# 6e804f1c); rerun lu, jets and their controls with the same build.
{
export PATH=/opt/homebrew/bin:$HOME/.cargo/bin:$HOME/.local/bin:$PATH
O=$HOME/Source/i1169-arm; W=$HOME/Source/choptuik-i1169arm
echo "start3 $(date -u '+%F %T') UTC"
cd $W/hp && . $O/venv/bin/activate && python -c "import hpkernel; print('hpkernel', hpkernel.__file__)" || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
c() { n=$1; want=$2; shift 2; nice -n 10 python highm_check.py "$@" > $O/$n.3.log 2>&1; r=$?; echo "$n rc $r (want $want) $(date -u '+%T'): $(tail -1 $O/$n.3.log | cut -c1-160)"; }
c lu 0 lu --inputs=$O/ref/I1169-dh170/jets_md680/jets_md680.json --compare=$O/ref/I1169-dh170/lu/lu_md680.json
c lu_norefine 1 lu --inputs=$O/ref/I1169-dh170/jets_md680/jets_md680.json --compare=$O/ref/I1169-dh170/lu/lu_md680.json --mutate=norefine --Ms=32
c jets 0 jets --compare=$O/ref/I1169-dh170/jets_md680/jets_md680.json
c jets_kappa 1 jets --compare=$O/ref/I1169-dh170/jets_md680/jets_md680.json --mutate=kappa
echo "i1169arm3 done $(date -u '+%F %T') UTC"
exit
}
