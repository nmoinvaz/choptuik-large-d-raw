#!/bin/bash
# check_1295.sh [--mutate=lock|commit|banner|lane|worktree] : the checks of t5's m388 order (PR #1295 build). Exit 0 when all pass.
# Each --mutate breaks one input on purpose and the check named must then fail (exit 1).
S=$HOME/Source; W=$S/choptuik-i1295; V=$S/venv-1295; O=$S/raw-1274/I1295-mm5/build
MUT=${1#--mutate=}
[ "$1" = "" ] && MUT=none
fail=0
unset HP_FFT_DMAT
say() { echo "$1: $2"; }

# 0. the worktree is at the ordered commit
WANT=d1d5147d94eaa3d955e4240745c1a21a1b8e5b49
[ "$MUT" = worktree ] && WANT=d1d5147d94eaa3d955e4240745c1a21a1b8e5b48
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

# 4. the running lanes' venvs are bit for bit what they were before the build (venv-1294 now serves the walk pair, venv-1274 the older runs)
i=0
while read -r BEFORE NAME; do
  i=$((i+1))
  SO=$(ls "$S/$NAME"/lib/python3.*/site-packages/hpkernel/_hpkernel*.so | head -n 1)
  NOW=$(shasum -a 256 "$SO" | cut -d' ' -f1)
  [ "$MUT" = lane ] && [ $i -eq 1 ] && BEFORE=0${BEFORE#?}
  if [ "$NOW" = "$BEFORE" ]; then say "$NAME .so" "ok $NOW"; else say "$NAME .so" "FAIL $NOW (before $BEFORE)"; fail=1; fi
done < "$O/before_so.txt"

echo "check_1295 rc $fail"
exit $fail
