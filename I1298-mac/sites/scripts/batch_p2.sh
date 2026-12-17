#!/bin/bash
# review_p2's site scripts: p2_lc.py (run_p2_lc.sh's runs), p2_b8.py, p2_lcj.py, each on both backends
export OUT=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/i1298
export ROOT=/Users/nathan/Source/choptuik-large-d/.claude/worktrees/agent-a11e7bf021517b6e1
P=$OUT/scripts/pair.sh
D=solver/proof/review_p2
date -u '+start %H:%M:%S'
$P p2_lc_lip $D p2_lc.py --lip
for m in rho2 gF d0r4 phid; do $P p2_lc_lip_mut_$m $D p2_lc.py --lip --mutate=$m; done
$P p2_b8 $D p2_b8.py
$P p2_b8_mut_d0 $D p2_b8.py --mutate=d0
$P p2_lcj $D p2_lcj.py
for m in kernel Om; do $P p2_lcj_mut_$m $D p2_lcj.py --mutate=$m; done
date -u '+end %H:%M:%S'
