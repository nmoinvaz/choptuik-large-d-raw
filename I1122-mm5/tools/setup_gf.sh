#!/bin/zsh
# mm5: hp variants G (gated rule, multidouble be2f8358b4111d5e5b34135e45cc1eb280a09bce) and F (forced release/5.1 head, ede39e9384bdd6561549e88cf4c0551a41e5a593) over hp d40a9c62 (#1122)
{
R=$HOME/Source/i1122
export PATH=$HOME/.cargo/bin:$PATH
cd $R/repo
git fetch -q origin 2>&1 | tail -1
for p in "G be2f8358b4111d5e5b34135e45cc1eb280a09bce" "F ede39e9384bdd6561549e88cf4c0551a41e5a593"; do
  set -- ${=p}
  [ -d $R/hp_$1 ] || git worktree add --detach $R/hp_$1 d40a9c62
  python3 - $R/hp_$1/hp/Cargo.toml $2 <<'PY'
import re, sys
p, rev = sys.argv[1], sys.argv[2]
s = open(p).read()
s = s.replace('multidouble = "=5.1.0"', 'multidouble = "=5.2.0"', 1)
s, n = re.subn(r'(\[patch\.crates-io\]\nmultidouble = \{ git = "[^"]*", rev = ")[0-9a-f]+(" \})', lambda m: m.group(1) + rev + m.group(2), s)
assert n == 1, n
open(p, "w").write(s)
PY
  (cd $R/hp_$1/hp && cargo metadata --format-version 1 >/dev/null 2>$R/meta_$1.err; echo "$1 metadata exit $?"; git diff --stat | tail -2; grep -n 'name = "multidouble"' -A2 Cargo.lock | head -4)
done
echo setup done
exit
}
