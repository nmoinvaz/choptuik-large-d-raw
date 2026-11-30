#!/bin/bash
# dh370: hp worktree G = hp_BPN's commit and Cargo edits with multidouble pinned at be2f835 (gated rule, 5.1)
{
R=$HOME/Source/i1122
cd $R
[ -d hp_G ] || git -C src worktree add --detach $R/hp_G eaffd84f4ad327e53be8ee32acf55454dfec9fdb > /dev/null 2>&1
cp hp_BPN/hp/Cargo.toml hp_G/hp/Cargo.toml; cp hp_BPN/hp/Cargo.lock hp_G/hp/Cargo.lock
sed -i 's/c70b194aac6dc53fd98d4280aff36b6487764654/be2f8358b4111d5e5b34135e45cc1eb280a09bce/' hp_G/hp/Cargo.toml hp_G/hp/Cargo.lock
grep -c be2f8358 hp_G/hp/Cargo.toml hp_G/hp/Cargo.lock
(cd hp_G/hp && cargo metadata --format-version 1 --locked >/dev/null 2>&1; echo "metadata --locked exit $?")
git -C hp_G status -s | head
exit
}
