#!/bin/bash
# the five new stage 1 steps (lemma6_path_point and the four b7_ift steps) once, from a git archive of 7bef2fcacb5b034a49236eab31b824ecf622e3d7
set -u
cd $HOME/Source/choptuik-1158/solver/proof || exit 9
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
$HOME/Source/venv-i800/bin/python step5_run.py 1 --commit=7bef2fcacb5b034a49236eab31b824ecf622e3d7 --work=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad/step5_path_work --raw=/home/nathan/Source/choptuik-large-d-raw/I1158-dh370/step5-path --py=$HOME/Source/venv-i800/bin/python --jobs=1 --only=lemma6_path_point,b7_ift,b7_ift_mutJD,b7_ift_d0_1e6,b7_ift_d0_0 > /home/nathan/Source/choptuik-large-d-raw/I1158-dh370/step5-path/run.log 2>&1
echo $? > /home/nathan/Source/choptuik-large-d-raw/I1158-dh370/step5-path/run.exit
touch /home/nathan/Source/choptuik-large-d-raw/I1158-dh370/step5-path/done.txt
