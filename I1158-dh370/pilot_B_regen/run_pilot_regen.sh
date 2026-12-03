#!/bin/bash
# The 6a pilot of proof/A_lemmas_M.md section 10 as documented (relative paths, from solver/proof/), at LOHNER_ORDER 24, with the
# code of the branch head: a `git archive` of it, so the checkout is untouched. Outputs are copied to this folder afterwards.
set -u
RAWD=$HOME/Source/choptuik-large-d-raw/I1158-dh370/pilot_B_regen
WORK=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad/pilot_work
cd $HOME/Source/choptuik-1158 || exit 9
git rev-parse HEAD > $RAWD/commit.txt
git status --short > $RAWD/status.txt
git archive --format=tar HEAD solver | tar -x -C $WORK
cd $WORK/solver/proof || exit 9
date -u '+%Y-%m-%d %H:%M:%S' > $RAWD/start.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 env LOHNER_ORDER=24 $HOME/Source/venv-i800/bin/python lemma6_jump_M.py --M=3 --pilot=1e-10 --xi1=0.2 --rho=0.2 \
  --save-B=lemmas_M_runs/lemma6a_pilot_M3_B.json --json=lemmas_M_runs/lemma6a_pilot_M3_xi0.2.json > lemmas_M_runs/lemma6a_pilot_M3_xi0.2.log 2>&1
echo $? > $RAWD/exit.txt
date -u '+%Y-%m-%d %H:%M:%S' > $RAWD/end.txt
cp lemmas_M_runs/lemma6a_pilot_M3_B.json lemmas_M_runs/lemma6a_pilot_M3_xi0.2.json lemmas_M_runs/lemma6a_pilot_M3_xi0.2.log $RAWD/
