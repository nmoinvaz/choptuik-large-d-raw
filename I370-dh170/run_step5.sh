#!/bin/bash
# usage: run_step5.sh NAME COMMIT
# Reruns the seven step-5 steps that run lemma6_jump_M.py (#1159's inventory) from a copy of the stored folder
# I1159-dh370/step5-F3: its exits.tsv rows and outputs of those steps are removed, the other steps stay finished (a resume).
# The work copy is `git archive COMMIT solver`. Stage 3 starts first (jump_M5, 24 min), stage 2 a few seconds later.
NAME=$1; COMMIT=$2
F3=$HOME/Source/raw-i1162/I1159-dh370/step5-F3
W=$HOME/Source/i370-work
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
HERE=$HOME/Source/choptuik-370/solver/proof
LOG=$HOME/Source/raw-i1162/I370-dh170/logs
[ -e "$W/$NAME-raw" ] && { echo "$W/$NAME-raw exists"; exit 1; }
mkdir -p "$W"
cp -r "$F3" "$W/$NAME-raw"
cd "$W/$NAME-raw" || exit 1
for j in jump_M3 jump_M3_partial jump_M3_coords jump_M5 jump_M5_partial jump_M5_coords jump_M5_swap; do
  grep -v "^$j"$'\t' exits.tsv > x.tmp && mv x.tmp exits.tsv
  rm -f "step_logs/$j.log"
done
rm -f lemmas_M_runs/lemma6a_M3_cert.json lemmas_M_runs/lemma6a_M3_cert_B.json lemmas_M_runs/lemma6a_M5_cert.json lemmas_M_runs/lemma6a_M5_cert_B.json
cd "$HERE"
( "$PY" step5_run.py 3 --commit="$COMMIT" --work="$W/$NAME-wd" --raw="$W/$NAME-raw" --py="$PY" --jobs=2 \
    --only=jump_M5,jump_M5_partial,jump_M5_coords,jump_M5_swap > "$LOG/step5_${NAME}_stage3.log" 2>&1; echo $? > "$LOG/step5_${NAME}_stage3.rc" ) &
timeout 20 tail -f /dev/null
( "$PY" step5_run.py 2 --commit="$COMMIT" --work="$W/$NAME-wd" --raw="$W/$NAME-raw" --py="$PY" --jobs=1 \
    --only=jump_M3,jump_M3_partial,jump_M3_coords > "$LOG/step5_${NAME}_stage2.log" 2>&1; echo $? > "$LOG/step5_${NAME}_stage2.rc" ) &
wait
date -u '+%Y-%m-%d %H:%M' > "$LOG/step5_${NAME}.end"
