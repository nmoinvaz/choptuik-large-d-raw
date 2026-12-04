#!/bin/bash
{
set -u
exec > $HOME/Source/md680-checks.log 2>&1
date -u '+start %F %T UTC'
RAW=$HOME/Source/raw-wt-i1169; I=$RAW/I1169-dh170
cd $RAW || exit 1
git status --short | head -5
git fetch -q origin && git checkout -q --detach origin/main || exit 1
git sparse-checkout add '/T81/ref_main.json' '/T81/scaled_main.json' '/I1169-dh170/' || exit 1
git log --oneline -1
ls $I/jets_md680/jets_md680.json $I/check5_md680/modecount_D30.0688_M64_evals_md680.jsonl $RAW/T81/ref_main.json $RAW/I609-macm3/states/modecount_state_D30.0688_M64.npz $RAW/I473-macm3/data/modecount_D30.0688_M64_evals.jsonl || exit 1
W=$HOME/Source/choptuik-md680; cd $W && git log --oneline -1
source $HOME/venv-md680/bin/activate
(cd hp/modecount_cx && cargo fetch --locked) && (cd hp && CARGO_PROFILE_RELEASE_STRIP=false bash modecount_build.sh) > $HOME/Source/md680-mcx-build.log 2>&1; echo "modecount_cx build rc $?"
python -c "import hpkernel, multidouble; print(hpkernel.__file__, multidouble.__file__)"
cd hp && export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
O=$HOME/Source/md680-out; mkdir -p $O
run() { local name=$1; shift; "$@" > $O/$name.log 2>&1; local rc=$?; echo "$name rc $rc"; tail -n 2 $O/$name.log | cut -c1-200; }
nice -n 10 python -I modecount_check.py $RAW/I609-macm3/states/modecount_state_D30.0688_M64.npz --M=64 --threads=1 --quick --regress=$I/check5_md680/modecount_D30.0688_M64_evals_md680.jsonl --regress_n=4 --out=$O/mc_new.jsonl > $O/mc_new.log 2>&1 & P1=$!
nice -n 10 python -I modecount_check.py $RAW/I609-macm3/states/modecount_state_D30.0688_M64.npz --M=64 --threads=1 --quick --regress=$RAW/I473-macm3/data/modecount_D30.0688_M64_evals.jsonl --regress_n=4 --out=$O/mc_old.jsonl > $O/mc_old.log 2>&1 & P2=$!
run ref_T81 nice -n 10 python highm_check.py ref --compare=$RAW/T81/ref_main.json --Ms=48,64,80
run ref_T81_tampered nice -n 10 python highm_check.py ref --compare=$I/bump/ref_main_tampered.json --Ms=48
run scaled nice -n 10 python highm_check.py scaled --compare=$RAW/T81/scaled_main.json
run scaled_tampered nice -n 10 python highm_check.py scaled --compare=$I/bump/scaled_main_tampered.json
run jets nice -n 10 python highm_check.py jets --compare=$I/jets_md680/jets_md680.json
run jets_kappa nice -n 10 python highm_check.py jets --compare=$I/jets_md680/jets_md680.json --mutate=kappa
(cd ../solver/proof && python la_dd_bits.py) > $O/la_dd_bits.txt 2>&1; diff --strip-trailing-cr $O/la_dd_bits.txt $I/bump/la_dd_bits_6.8.0.txt > $O/la_dd_bits.diff; echo "la_dd_bits diff rc $?"
wait $P1; echo "mc_new rc $?"; tail -n 2 $O/mc_new.log | cut -c1-200
wait $P2; echo "mc_old rc $?"; tail -n 2 $O/mc_old.log | cut -c1-200
date -u '+md680 checks done %F %T UTC'
exit
}
