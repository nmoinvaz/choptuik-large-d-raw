#!/bin/bash
# smoke_smeab.sh : t5's m411. Whether the walk's Newton step reaches SME's D-products on the patched build: two short
# bench_step runs on W51r's state (2 threads, killed by timeout after 240 s, beside the lanes), one as built and one
# with MD_SME_DMAT_USERS=0. Pass: the first prints "first SME dmat product" and the second prints "at most 0" and not
# "first SME dmat product". Exits 1 on any other outcome. DRY=1 prints the commands.
S=$HOME/Source; W=$S/choptuik-smeab; V=$S/venv-smeab; O=$S/raw-1274/I1295-mm5/sme_ab
X=$S/choptuik-i1295/hp/i1295/bench_step.py
Z=$S/raw-1274/I1153-mm5/frontier/h22/R4/W51r/nh3093125h22wr_D3.009313_M320.npz
mkdir -p "$O/smoke"
run() { # NAME ENV
  cmd="cd $W/hp && env $2 nice -n 10 timeout 240 $V/bin/python $X step $O/smoke/$1 $Z --threads 2 --match out --plan stored"
  echo "$(date -u '+%F %T') $1: $cmd"
  [ -n "$DRY" ] && return 0
  ( cd "$W/hp" && env -u HP_FFT_DMAT -u HP_COMPACT_DMAT -u MD_SME_DMAT_USERS $2 nice -n 10 timeout 240 \
      "$V/bin/python" "$X" step "$O/smoke/$1" "$Z" --threads 2 --match out --plan stored ) > "$O/smoke/$1.log" 2>&1
  echo "$(date -u '+%F %T') $1 rc $? (124: stopped by the timeout)"
}
run on HP_UNUSED=1
run off MD_SME_DMAT_USERS=0
[ -n "$DRY" ] && exit 0
ok=1
grep -q "first SME dmat product" "$O/smoke/on.log" && echo "OK   on: SME formed a product" || { echo "BAD  on: no SME product"; ok=0; }
grep -q "SME dmat users at most" "$O/smoke/on.log" && { echo "BAD  on: the cap was set"; ok=0; }
grep -q "SME dmat users at most 0" "$O/smoke/off.log" && echo "OK   off: cap 0 read" || { echo "BAD  off: cap 0 not read"; ok=0; }
grep -q "first SME dmat product" "$O/smoke/off.log" && { echo "BAD  off: SME formed a product"; ok=0; } || echo "OK   off: no SME product"
[ $ok -eq 1 ] && echo "smoke PASS" || { echo "smoke FAIL"; exit 1; }
