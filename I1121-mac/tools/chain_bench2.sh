#!/bin/zsh
# the bench groups on the final tree, after the tests and the hash chain have finished (no run of mine beside it)
S=/private/tmp/claude-501/-Users-nathan-Source-multidouble-i1120/5c9f3802-2eb2-4817-8862-316401331b41/scratchpad
L=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/afb99455-a815-419f-becf-38b07aee7d3a/scratchpad/cargo_a.lock
while [ ! -f $S/hash/b2.done ]; do sleep 20; done
cd /Users/nathan/Source/multidouble-i1121
{ git log --oneline -1; uptime; date -u +%FT%TZ; } > $S/mac-bench2.env
nice -n 10 lockf -k $L env CARGO_BUILD_JOBS=2 cargo bench --bench series > $S/mac-bench2.log 2>&1
{ echo "exit $?"; uptime; date -u +%FT%TZ; } >> $S/mac-bench2.env
echo done > $S/mac-bench2.done
