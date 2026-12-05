#!/bin/bash
# #1226: every step again from a raw-data checkout.   bash run_all.sh RAW OUTDIR      (python = ~/venv/bin/python, all under nice -n 10)
# RAW holds I1177-win2/below216/{D179.5,D187.5,D196.0,D206.0}, I1177-mm5/below250/D216.13125, I1220-win2/D150.0_chain_rls13, I1221-sprite.
set -u
RAW=$(readlink -f "$1"); OUT=$(mkdir -p "$2" && readlink -f "$2"); H=$(dirname "$(readlink -f "$0")"); PY="nice -n 10 $HOME/venv/bin/python -I"
cd "$OUT" && mkdir -p scores controls
cp $H/{compare_arrival.py,extract_tail.py,extract_mutation_control.sh,xcheckM_check.py,real_1221.json,predictions_1221.json,t_exact.py,d1_1226.py,score_table.py} . 2>/dev/null
mk(){ mkdir -p $2/rls13 $2/tail; for f in record.jsonl grade.txt rls13/release_ls.jsonl rls13/direct_s.jsonl tail/release_ls.jsonl tail/direct_s.jsonl; do cp $1/$f $2/$f; done; }
mk $RAW/I1177-win2/below216/D196.0 view_train/I1177-win2/below216/D196.0
mk $RAW/I1177-win2/below216/D206.0 view_train/I1177-win2/below216/D206.0
mk $RAW/I1177-mm5/below250/D216.13125 view_train/I1177-mm5/below250/D216.13125
mk $RAW/I1177-win2/below216/D179.5 view_arr/I1177-win2/below216/D179.5
mk $RAW/I1177-win2/below216/D187.5 view_arr/I1177-win2/below216/D187.5
mk $RAW/I1220-win2/D150.0_chain_rls13 view_arr/I1177-I1220win2/D150.0_chain_rls13
echo "== S0 sha256"; sha256sum predictions_1221.json $RAW/I1221-sprite/predictions_1221.json; cat $RAW/I1221-sprite/predictions_1221.sha256
echo "== S1 training rows"; $PY extract_tail.py view_train train.csv train_split.txt; echo "extract rc=$?"
$PY - $RAW/I1221-sprite/tail_rows.csv <<'P'
import csv, sys
tr={r['D_str']:r for r in csv.DictReader(open('train.csv'))}
ref={r['D_str']:r for r in csv.DictReader(open(sys.argv[1]))}
for k,r in tr.items():
    print(k, 'columns differing from I1221 tail_rows.csv (except folder):', [c for c in r if c!='folder' and r[c]!=ref[k][c]])
P
echo "== S1 mutation control"; bash extract_mutation_control.sh $RAW
$PY t_exact.py t_exact_train.json view_train/I1177-win2/below216/D196.0 view_train/I1177-win2/below216/D206.0 view_train/I1177-mm5/below250/D216.13125
echo "== S1 arrivals"; $PY extract_tail.py view_arr arrivals.csv arrivals_split.txt; echo "extract rc=$?"
$PY t_exact.py t_exact_arr.json view_arr/I1177-win2/below216/D179.5 view_arr/I1177-win2/below216/D187.5 view_arr/I1177-I1220win2/D150.0_chain_rls13
echo "== S2 selftest"; $PY compare_arrival.py --selftest $RAW > selftest.txt; echo "selftest rc=$?"; tail -1 selftest.txt
python3 - <<'P'
import json
P=json.load(open('predictions_1221.json'))
for name,f in [('signflip',lambda p:{**p,'T_pred':-p['T_pred']}),('x105',lambda p:{**p,'T_pred':p['T_pred']*1.05})]:
    Q=json.loads(json.dumps(P))
    for k in Q['predictions']: Q['predictions'][k]=f(Q['predictions'][k])
    json.dump(Q,open(f'controls/predictions_{name}.json','w'),indent=1)
P
: > controls/controls.txt
for spec in "179.5 view_arr/I1177-win2/below216/D179.5" "187.5 view_arr/I1177-win2/below216/D187.5" "150 view_arr/I1177-I1220win2/D150.0_chain_rls13"; do
  set -- $spec; k=$1; d=$2
  $PY compare_arrival.py predictions_1221.json $d $k > scores/score_$k.json; echo "== S2 D $k score rc=$?"
  $PY compare_arrival.py predictions_1221.json $d $k --scale=1.05 > scores/score_${k}_x105.json; echo "   x1.05 of T: rc=$? $(jq -c '{miss_over_0p1E,passes_0p1E}' scores/score_${k}_x105.json)"
  for name in signflip x105; do $PY compare_arrival.py controls/predictions_$name.json $d $k > controls/score_${name}_$k.json; echo "$name D$k rc=$? $(jq -c '{miss_over_0p1E,passes_0p1E}' controls/score_${name}_$k.json)" >> controls/controls.txt; done
done
$PY score_table.py predictions_1221.json $RAW/I1221-sprite/tail_rows.csv score_table.md scores/score_179.5.json:$(git -C $RAW log -1 --format=%h -- I1177-win2/below216/D179.5/record.jsonl) scores/score_187.5.json:$(git -C $RAW log -1 --format=%h -- I1177-win2/below216/D187.5/record.jsonl) scores/score_150.json:$(git -C $RAW log -1 --format=%h -- I1220-win2/D150.0_chain_rls13/record.jsonl) > /dev/null
echo "== S4 D1"; $PY d1_1226.py d1_1226.json view_train/I1177-win2/below216/D196.0 view_train/I1177-win2/below216/D206.0 view_train/I1177-mm5/below250/D216.13125 view_arr/I1177-win2/below216/D179.5 view_arr/I1177-win2/below216/D187.5 view_arr/I1177-I1220win2/D150.0_chain_rls13 | tee d1_1226.txt; echo "d1 rc=$?"
