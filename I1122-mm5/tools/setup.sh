#!/bin/zsh
# mm5 setup for #1122: own clone and worktrees of hp variants A and B under ~/Source/i1122
{
R=$HOME/Source/i1122
mkdir -p $R
cd $R
[ -d repo ] || git clone --reference $HOME/Source/choptuik-large-d --branch wip/i1122-inline git@github.com:nmoinvaz/choptuik-large-d.git repo
cd repo
git fetch origin wip/i1122-inline
git rev-parse HEAD
for p in "A f91c9c1e" "B a8166a6a"; do
  set -- ${=p}
  [ -d $R/hp_$1 ] || git worktree add --detach $R/hp_$1 $2
  echo "$1 $(git -C $R/hp_$1 rev-parse HEAD)"
  grep -n '^multidouble = { git' $R/hp_$1/hp/Cargo.toml | cut -c1-200
done
git diff --stat d40a9c62 f91c9c1e | tail -3
git diff --stat d40a9c62 a8166a6a | tail -3
echo setup done
exit
}
