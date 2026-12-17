#!/bin/bash
# build_start_m445.sh: build_start.sh with three changes (t5 m441, m445): march_rn_m445.py (B1 and B2's margin clause reported, not gated; B2 gates its
# consistency clause only; npz saved whatever B2 and KEEP said; exit 1 when B2 or KEEP failed), sign and zero controls need rc 1 with any " FAIL" line
# (B1 no longer gates), build_gate_m445.py. The rest of this header is build_start.sh's. build_start.sh itself is a shim that runs this file (m445).
# v2 (t5 m447, between points): the "build start" line names the march script it runs and its sha256; v1 printed "march_rn.py of <rev>", stale text from build_start_pre_m445.sh.
# build_start.sh OUT TAG D Z1 Z2 Z3 Z4 THREADS : the start of one lane-B point built instead of copied (t5's 2026-12-15 order), dh610's recipe
# (raw I1153-dh610/nh/h22/desk_h22.md at 2f0a50758, tests iv and iv0; march_rn.py --build, cubic through Z1..Z4 with Z1 the nearest D, --delta0 quad
# --hold_k 0). Two controls first: --mutate sign and --mutate zero must each exit 1 AND print "B1: FAIL" (an exit 1 from a missing refs file or any
# other SystemExit does not count). Then the build, which must exit 0 with "B1: pass" and "B2: pass", and build_gate.py must find state 0 max|F| not
# above 1e-3. The last line printed is "BUILD yes NPZ F" or "BUILD no REASON" (exit 0 or 1); the transcript is in OUT/build_start.out.
# KEEP=1 (t5's 2026-12-15 order, main d069412f): the build gets --keep_chart (Z1's own h, h' and plan), a third control --mutate keep must exit 1
# with a " KEEP: FAIL" line, and the gate also needs the "KEEP: pass" line. Without KEEP the script is the one that made the W13 start of 2026-12-15.
# Overrides for tests: MARCH (the script), BPY (python), REFS, BNICE, FMAX, HP (the hp directory of the worktree), KEEP.
set -u
OUT=$1; TAG=$2; D=$3; Z1=$4; Z2=$5; Z3=$6; Z4=$7; THR=$8
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22
HP=${HP:-$HOME/Source/choptuik-1153p/hp}
KEEP=${KEEP:-}
MARCH=${MARCH:-i1153/march_rn_m445.py}; BPY=${BPY:-$HOME/Source/venv-1274/bin/python}; REFS=${REFS:-$HOME/Source/raw-1274}
mkdir -p "$OUT" || { echo "BUILD no cannot make $OUT"; exit 1; }
LOG=$OUT/build_start.out
say() { echo "$(date -u '+%H:%M:%S') $*" | tee -a "$LOG"; }
final() { echo "$*" | tee -a "$LOG"; }  # the line lane_b3.sh reads: no time stamp in front
cd "$HP" || { final "BUILD no cannot cd to $HP"; exit 1; }
for f in "$Z1" "$Z2" "$Z3" "$Z4"; do [ -f "$f" ] || { final "BUILD no missing state $f"; exit 1; }; done
for f in I1067-dh610/series_D3.0475_M512_N12.npz I1153-mac/p3/pilot_predictions.csv; do [ -f "$REFS/$f" ] || { final "BUILD no refs file $REFS/$f missing"; exit 1; }; done
say "build start D $D tag $TAG threads $THR, script $(basename "$MARCH") sha256 $(shasum -a 256 "$MARCH" | cut -c1-16) in the worktree at hp rev $(git -C "$HP" rev-parse --short=8 HEAD), states $(for z in "$Z1" "$Z2" "$Z3" "$Z4"; do basename "$z"; done | tr '\n' ' ')"
for mu in sign zero ${KEEP:+keep}; do
  mark=' FAIL'; [ "$mu" = keep ] && mark=' KEEP: FAIL'
  nice -n ${BNICE:-10} "$BPY" -I -u "$MARCH" --build "$OUT" "$Z1" "$Z2" "$Z3" "$D" --tag ${TAG}_$mu --threads "$THR" --mutate $mu --delta0 quad ${KEEP:+--keep_chart} \
    --hold_k 0 --z4 "$Z4" --refs "$REFS" > "$OUT/${TAG}_${mu}_build.out" 2>&1
  rc=$?
  say "control $mu rc $rc (must be 1 with a$mark line: $(grep -c "$mark" "$OUT/${TAG}_${mu}_build.out") such lines)"
  if [ $rc -ne 1 ] || ! grep -q "$mark" "$OUT/${TAG}_${mu}_build.out"; then
    final "BUILD no control $mu did not fail at${mark% FAIL} (rc $rc)"; exit 1
  fi
done
nice -n ${BNICE:-10} "$BPY" -I -u "$MARCH" --build "$OUT" "$Z1" "$Z2" "$Z3" "$D" --tag ${TAG} --threads "$THR" --delta0 quad ${KEEP:+--keep_chart} --hold_k 0 --z4 "$Z4" \
  --refs "$REFS" > "$OUT/${TAG}_build.out" 2>&1
rc=$?
say "build rc $rc"
[ $rc -eq 0 ] || { final "BUILD no the build exited $rc (B1 or B2 or the march failed; see ${TAG}_build.out)"; exit 1; }
g=$("$BPY" -I "$H/build_gate_m445.py" "$OUT" "$TAG" ${FMAX:+--fmax $FMAX} ${KEEP:+--keep} 2>&1)
grc=$?
say "gate: $g"
[ $grc -eq 0 ] || { final "BUILD no $g"; exit 1; }
final "BUILD yes $g"
exit 0
