#!/bin/bash
# the new stage 1 steps (box, Krawczyk, lemma 6a with its two controls, the four b7_ift) once, from a git archive of f0284586c91bb8b60c830c256019d2a9fcd6635d
set -u
cd $HOME/Source/choptuik-1158/solver/proof || exit 9
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 $HOME/Source/venv-i800/bin/python step5_run.py 1 --commit=f0284586c91bb8b60c830c256019d2a9fcd6635d --work=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad/step5_box_work_f0284586 --raw=/home/nathan/Source/choptuik-large-d-raw/I1158-dh370/step5-box --py=$HOME/Source/venv-i800/bin/python --jobs=3 --only=lemma6_path_point,lemma6_path_box,lemma6_krawczyk,lemma6_jump,lemma6_jump_swap,lemma6_jump_coords,b7_ift,b7_ift_mutJD,b7_ift_d0_1e6,b7_ift_d0_0 > /home/nathan/Source/choptuik-large-d-raw/I1158-dh370/step5-box/run.log 2>&1
echo $? > /home/nathan/Source/choptuik-large-d-raw/I1158-dh370/step5-box/run.exit
touch /home/nathan/Source/choptuik-large-d-raw/I1158-dh370/step5-box/done.txt
