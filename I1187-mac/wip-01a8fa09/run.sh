#!/bin/bash
# #1187 on arm64 macOS: the wip/i1187 checks dh170 listed, one BLAS thread, each with a 30 min timeout
{
cd /Users/nathan/Source/choptuik-merge-sp/solver/matter || exit 1
O=/private/tmp/claude-501/s/304358282356/scratchpad/i1187mac
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
P=/Users/nathan/venv-314/bin/python
echo "head $(git rev-parse --short=8 HEAD) $(date -u '+%F %T') UTC"
run() { n=$1; shift; nice -n 10 timeout 1800 $P "$@" > $O/$n.log 2>&1; echo "$n rc $? $(date -u '+%T')"; }
run eigs_plain ell_eigs.py planted_ill
run eigs_lift ell_eigs.py planted_ill --lift
run eigs_lift_nolift ell_eigs.py planted_ill --lift --mutate=nolift
run eig ell_eig.py planted_ill
run eig_nolift ell_eig.py planted_ill --mutate=nolift
run overlap ell_overlap.py planted
for m in border trans vec; do run overlap_$m ell_overlap.py planted --mutate=$m; done
run twovar i1103_twovar.py $O/twovar.json
run twovar_zeroB i1103_twovar.py $O/twovar_zeroB.json --mutate=zeroB
echo "i1187mac done $(date -u '+%F %T') UTC"
exit
}
