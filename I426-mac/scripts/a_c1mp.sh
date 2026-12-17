#!/usr/bin/env bash
# Lemma 6a(5), #426: capd_m5 c1mp (128-bit C^1 doubleton, order 16, tol TOL) from #189's start box at xi1 = 0.3
# (w over p^ +- 1e-18) to xi_a = 0.067, then compare.py a against I184's X and B: --expect=inside for the clean run,
# --expect=miss for MUT=eps (#189's coefficient mutation, the 2 of -(2 + s) Q scaled by 1 + 1e-5). TOL sets the
# tolerance (default 1e-30; another value prefixes the logs with t<TOL>_) and CAP the wall cap in seconds (default 4 h).
# Run under nice -n 10. W = the review_189 directory (built with build.sh), B = I184-macm3/B_M5_sub1e-18_phat.json
# of the raw-data repository, R = this folder.
set -u
W=${W:?set W to solver/proof/review_189}
B=${B:?set B to I184-macm3/B_M5_sub1e-18_phat.json}
R=${R:-$(cd "$(dirname "$0")/.." && pwd)}
PY=${PY:-python3}
MUT=${MUT:-none}
TOL=${TOL:-1e-30}
CAP=${CAP:-14400}
PRE=""
[ "$TOL" = 1e-30 ] || PRE="t${TOL}_"
export CAPD_M5_PROGRESS=10
if [ "$MUT" = eps ]; then TAG=${PRE}mut_eps; CA=(--eps=1e-5); EXP=miss; else TAG=${PRE}clean; CA=(); EXP=inside; fi
"$W/run.sh" "$R/a_c1mp_$TAG.log" timeout "$CAP" "$W/build/capd_m5" c1mp "$R/inputs/start6a_I184_phat.txt" \
  "$R/inputs/path6a.txt" --prec=128 --order=16 --tol="$TOL" ${CA[@]+"${CA[@]}"}
cd "$W" && "$W/run.sh" "$R/cmp_a_c1mp_$TAG.log" "$PY" compare.py a "$R/a_c1mp_$TAG.log" "$B" --expect=$EXP \
  --json="$R/cmp_a_c1mp_$TAG.json"
