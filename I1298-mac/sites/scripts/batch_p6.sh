#!/bin/bash
# review_p6 (model.py's outward rounding): notes/P6_route3_review.md section 10's commands, the whole chain on one backend
# then on the other, its JSON files in one fixed folder ($OUT/p6json) moved to sites/p6json_<arm> after each chain
export OUT=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/i1298
export ROOT=/Users/nathan/Source/choptuik-large-d/.claude/worktrees/agent-a11e7bf021517b6e1
R=$OUT/scripts/site_run.sh
D=solver/proof/review_p6
J=$OUT/p6json
for arm in 0 1; do
  date -u "+arm $arm start %H:%M:%S"
  mkdir -p $J
  $R p6_ampcheck $arm $D ampcheck.py
  $R p6_explicit $arm $D explicit.py --json=$J/explicit.json
  $R p6_interior $arm $D interior.py --json=$J/interior.json
  $R p6_head_certify $arm $D head.py --certify --json=$J/head.json
  $R p6_head_check $arm $D head.py --check
  $R p6_constants $arm $D constants.py $J/explicit.json $J/interior.json $J/head.json $J/constants.json
  $R p6_tailcheck_1000 $arm $D tailcheck.py $J/constants.json 1000
  $R p6_tailcheck_plant $arm $D tailcheck.py $J/constants.json 200 --mutate=plant
  $R p6_head_check_mut_b7 $arm $D head.py --check --mutate=b7
  $R p6_controls $arm $D controls.py
  mv $J $OUT/sites/p6json_$arm
  date -u "+arm $arm end %H:%M:%S"
done
for t in ampcheck explicit interior head_certify head_check constants tailcheck_1000 tailcheck_plant head_check_mut_b7 controls; do
  /Users/nathan/Source/venv-gmpy2/bin/python $OUT/scripts/compare_sites.py $OUT/sites p6_${t}_0 p6_${t}_1 --root=$ROOT > $OUT/sites/p6_$t.cmp
  echo "p6_$t: exit $(cat $OUT/sites/p6_${t}_0.rc) / $(cat $OUT/sites/p6_${t}_1.rc), $(tail -1 $OUT/sites/p6_$t.cmp)"
done
diff -r $OUT/sites/p6json_0 $OUT/sites/p6json_1 > $OUT/sites/p6json.diff && echo "p6json: IDENTICAL" || echo "p6json: DIFFERENT"
