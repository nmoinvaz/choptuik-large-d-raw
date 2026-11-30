#!/bin/bash
# far_setup.sh: dh370 hp worktrees AJ and GJ (#1122, t5's far-point timing): hp_A's and hp_G's commits plus wip/i1117-jvp-s's
# a6f2eec4 (Solver.jvp_s), applied without committing, so the only difference between AJ and GJ is the multidouble pin.
{
R=$HOME/Source/i1122
cd $R
git -C src fetch -q origin wip/i1117-jvp-s || { echo "fetch failed"; exit 1; }
git -C src cat-file -e a6f2eec4 || { echo "a6f2eec4 missing"; exit 1; }
[ -d hp_AJ ] || git -C src worktree add --detach $R/hp_AJ f91c9c1e > /dev/null 2>&1
[ -d hp_GJ ] || git -C src worktree add --detach $R/hp_GJ eaffd84f4ad327e53be8ee32acf55454dfec9fdb > /dev/null 2>&1
cp hp_G/hp/Cargo.toml hp_GJ/hp/Cargo.toml; cp hp_G/hp/Cargo.lock hp_GJ/hp/Cargo.lock
for V in AJ GJ; do
  git -C hp_$V cherry-pick -n a6f2eec4 > /dev/null 2>&1; echo "$V cherry-pick exit $?"
  git -C hp_$V status -s | head; git -C hp_$V rev-parse --short HEAD
  grep -n '^multidouble = ' hp_$V/hp/Cargo.toml | cut -c1-120; grep -n 'multidouble = { git' hp_$V/hp/Cargo.toml | cut -c1-200
done
grep -c "fn jvp_s" hp_AJ/hp/src/python.rs hp_GJ/hp/src/python.rs
exit
}
