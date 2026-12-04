#!/bin/bash
{
set -u
exec > $HOME/Source/lu-checks.log 2>&1
date -u '+start %F %T UTC'
RAW=$HOME/Source/raw-wt-i1169; I=$RAW/I1169-dh170
cd $RAW && git fetch -q origin && git checkout -q --detach origin/main || exit 1
ls $I/lu/lu_md680.json $I/jets_md680/jets_md680.json || exit 1
W=$HOME/Source/choptuik-lu; cd $HOME/Source/choptuik-large-d && git fetch -q origin || exit 1
[ -e $W ] || git worktree add -q --detach $W origin/check/lu-bits || exit 1
cd $W && git log --oneline -1
source $HOME/venv-md680/bin/activate
python -c "import hpkernel, multidouble; print(hpkernel.__file__, multidouble.__file__)"
cd hp && export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
nice -n 10 python highm_check.py lu --inputs=$I/jets_md680/jets_md680.json --compare=$I/lu/lu_md680.json > $HOME/Source/lu-out.log 2>&1; echo "lu rc $?"; tail -n 2 $HOME/Source/lu-out.log
nice -n 10 python highm_check.py lu --inputs=$I/jets_md680/jets_md680.json --compare=$I/lu/lu_md680.json --mutate=norefine --Ms=32 > $HOME/Source/lu-ctl.log 2>&1; echo "lu control rc $?"; tail -n 2 $HOME/Source/lu-ctl.log
date -u '+lu checks done %F %T UTC'
exit
}
