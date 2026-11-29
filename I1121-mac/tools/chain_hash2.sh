#!/bin/zsh
# rebuild the hash program against the final tree, rerun the short and long hashes, compare with 0d9c688's
S=/private/tmp/claude-501/-Users-nathan-Source-multidouble-i1120/5c9f3802-2eb2-4817-8862-316401331b41/scratchpad
L=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/afb99455-a815-419f-becf-38b07aee7d3a/scratchpad/cargo_a.lock
while [ ! -f $S/mac-final2.done ]; do sleep 20; done
cd $S/hash/b
git -C /Users/nathan/Source/multidouble-i1121 log --oneline -1 > $S/hash/b2.rev
nice -n 10 lockf -k $L env CARGO_BUILD_JOBS=2 cargo build --release > $S/hash/b2.build.log 2>&1
nice -n 10 ./target/release/hash > $S/hash/b2.out
MD_HASH_LONG=1 MD_HASH_MUT=128 nice -n 10 ./target/release/hash > $S/hash/b2.long128.out
MD_HASH_LONG=1 nice -n 10 ./target/release/hash > $S/hash/b2.long0.out
MD_HASH_MUT=6 nice -n 10 ./target/release/hash > $S/hash/b2.ctl.out
echo done > $S/hash/b2.done
