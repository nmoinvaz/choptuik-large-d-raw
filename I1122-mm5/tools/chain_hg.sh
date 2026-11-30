#!/bin/bash
# chain_hg.sh: same-machine bit checks of the gated kernel G and the forced kernel F (#1122): hashes, then the octo-double set.
{
R=$HOME/Source/i1122
for V in G F; do
  bash $R/hash_all.sh $V > $R/hash_$V.out 2>&1
  bash $R/octo_all.sh $V > $R/octo_$V.out 2>&1
done
echo "chain_hg done $(date -u +%T)" > $R/chain_hg.out
exit
}
