#!/bin/bash
# stage_raw.sh: copy the review's outputs into ~/Source/i1185-raw-stage/I1185-dh370 (no symlinks, no data jsonl copies that equal the converge stage's)
W=~/Source/i1185-dh370-work; L=~/Source/i1185-dh370-logs; O=~/Source/i1185-raw-stage/I1185-dh370
mkdir -p $O/probe $O/ds $O/logs $O/scripts $O/stages $O/audit $O/svg $O/pfull $O/rundirs
cp -p $L/*.log $L/*.time $L/*.txt $L/*.json $O/logs/ 2>/dev/null
for d in entire_cert; do :; done
cp -rp $L/rebuild_main $L/rebuild_branch $L/rebuild_head_main $O/logs/ 2>/dev/null
cp -rp $L/honest_main $O/audit/main; cp -rp $L/honest_final $O/audit/routed
cp -p $L/stages_reg_main.json $L/stages_reg_final.json $O/audit/
cp -p $L/run_stages.py $L/cmp_items.py $W/chain.sh $W/drive.sh $W/ctrl.py $W/ctrl_run.sh $W/mkrundir.py $W/plants_full.sh $W/cmpkeys.py $W/merge_eval.py $W/diff_items.py $W/stage_raw.sh $O/scripts/
cp -p $W/*.chain.log $W/drive.log $W/pfull_final_k2?.log $O/stages/ 2>/dev/null
for t in main final; do for k in 20 21 22; do
  d=$O/stages/$t/k$k; mkdir -p $d
  for s in converge plants plants-check real ring calib recomplete project combine table; do
    cp -p $W/$t/k$k/$s.json $W/$t/k$k/$s.log $W/$t/k$k/$s.out $d/ 2>/dev/null
    dd=$W/$t/k$k/data_$s
    if [ -d $dd ]; then mkdir -p $d/data_$s; cp -p $dd/planted_checks_k$k.json $dd/planted_noise_k$k.jsonl $d/data_$s/ 2>/dev/null
      if ! cmp -s $dd/planted_results_k$k.jsonl $W/$t/k$k/data_converge/planted_results_k$k.jsonl; then cp -p $dd/planted_results_k$k.jsonl $d/data_$s/; fi
    fi
  done
done; done
cp -p $W/svg/* $O/svg/ 2>/dev/null; cp -rp $W/svg/. $O/svg/ 2>/dev/null
for k in k19real k19real_final; do mkdir -p $O/$k; cp -p $W/$k/real.out $O/$k/ 2>/dev/null
  for f in planted_checks_k19.json planted_noise_k19.jsonl planted_results_k19.jsonl; do cp -p $W/$k/data/$f $O/$k/ 2>/dev/null; done; done
for k in 20 22; do d=$O/pfull/k$k; mkdir -p $d; for f in plants.json plants.log plants.out; do cp -p $W/final/pfull_k$k/$f $d/; done
  mkdir -p $d/data; cp -p $W/final/pfull_k$k/data/planted_checks_k$k.json $W/final/pfull_k$k/data/planted_results_k$k.jsonl $d/data/; done
for k in 20 22; do d=$O/ds/k$k; mkdir -p $d/data; cp -p $W/final/ds$k/*.out $d/ 2>/dev/null; cp -p $W/final/ds$k/data/planted_checks_k$k.json $W/final/ds$k/data/planted_results_k$k.jsonl $d/data/; cp -p $W/final/ds_k$k.chain.log $d/; done
cp -p $W/cmp_plants.py $W/ds_chain.sh $O/scripts/
mkdir -p $O/probe; for v in main routed alt; do d=$O/probe/$v; mkdir -p $d/data; cp -p $W/one_$v/plants.out $W/one_$v/check.out $d/; cp -p $W/one_$v/data/planted_checks_k22.json $W/one_$v/data/planted_results_k22.jsonl $d/data/; cp -p $W/one_$v.log $d/; done
cp -p $W/plant_one.sh $O/scripts/
cp -rp rd_main $O/rundirs/rd_main; cp -rp rd_final $O/rundirs/rd_routed
find $O -name '._*' -delete; find $O -type l -delete
du -sh $O; find $O -type f -size +5M
