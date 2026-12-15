#!/bin/bash
# check_1294.sh [--mutate=lock|commit|banner|lane|worktree] : the checks of t5's 22:29 order. Exit 0 when all pass.
# Each --mutate breaks one input on purpose and the check named must then fail (exit 1).
S=$HOME/Source; W=$S/choptuik-i1294; V=$S/venv-1294; O=$S/raw-1274/I1294-mm5
MUT=${1#--mutate=}
[ "$1" = "" ] && MUT=none
fail=0
unset HP_FFT_DMAT
say() { echo "$1: $2"; }

# 0. the worktree is at the ordered commit
WANT=55e8acb2e8506dc50fb3cba836d447a431c90599
[ "$MUT" = worktree ] && WANT=55e8acb2e8506dc50fb3cba836d447a431c90598
GOT=$(git -C "$W" rev-parse HEAD)
if [ "$GOT" = "$WANT" ]; then say worktree "ok $GOT"; else say worktree "FAIL $GOT (want $WANT)"; fail=1; fi

# 1. the hpkernel banner line
B=$("$V/bin/python" -c "import hpkernel, multidouble; print('hpkernel', hpkernel.isa(), 'multidouble', multidouble.isa())" 2>&1 | tail -n 1)
[ "$MUT" = banner ] && B="hpkernel"
if echo "$B" | grep -q -E "^hpkernel [a-z0-9_]+ multidouble [a-z0-9_]+$"; then say banner "ok $B"; else say banner "FAIL '$B'"; fail=1; fi

# 2. the three crates in hp/Cargo.lock
ver() { awk -v n="$1" '$0=="name = \""n"\""{getline; gsub(/version = |"/,""); print; exit}' "$W/hp/Cargo.lock"; }
MD=10.3.0; [ "$MUT" = lock ] && MD=10.3.1
for pair in "multidouble $MD" "multishoot 10.1.1" "multisolver 0.9.1"; do
  set -- $pair
  G=$(ver "$1")
  if [ "$G" = "$2" ]; then say "lock $1" "ok $G"; else say "lock $1" "FAIL '$G' (want $2)"; fail=1; fi
done

# 3. the multidouble package's commit equals hp/pyproject.toml's
WC=$(sed -n 's/.*multidouble @ git+[^@]*@\([0-9a-f]*\)#.*/\1/p' "$W/hp/pyproject.toml")
[ "$MUT" = commit ] && WC=${WC%?}0
DU=$(ls "$V"/lib/python3.*/site-packages/multidouble-*.dist-info/direct_url.json 2>/dev/null | head -n 1)
GC=""
[ -n "$DU" ] && GC=$("$V/bin/python" -I -c "import json,sys; print(json.load(open(sys.argv[1]))['vcs_info']['commit_id'])" "$DU")
if [ -n "$GC" ] && [ "$GC" = "$WC" ]; then say "package commit" "ok $GC"; else say "package commit" "FAIL installed '$GC' pyproject '$WC'"; fail=1; fi

# 4. the lanes' venv is bit for bit what it was before the build
LANE=$(ls "$S"/venv-1274/lib/python3.*/site-packages/hpkernel/_hpkernel*.so | head -n 1)
NOW=$(shasum -a 256 "$LANE" | cut -d' ' -f1)
BEFORE=$(head -n 1 "$O/before_lane_so.txt" | awk '{print $1}')
[ "$MUT" = lane ] && BEFORE=0${BEFORE#?}
if [ "$NOW" = "$BEFORE" ]; then say "lane venv .so" "ok $NOW"; else say "lane venv .so" "FAIL $NOW (before $BEFORE)"; fail=1; fi

echo "check_1294 rc $fail"
exit $fail
