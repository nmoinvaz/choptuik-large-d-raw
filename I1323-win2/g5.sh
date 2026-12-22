export PYTHONUTF8=1 HP_HORIZON_RELAXED=1; cd /d/choptuik-forms-rate/hp; P=~/Source/venv-forms-rate/Scripts/python.exe; O=/d/choptuik-count-out; L=$O/lad23; date -u +%H:%M:%S
st() { for d in $2; do f=$(ls $L/release_ls_h*_D$d.0000.npz); $P form_s_gamma.py run $O/g_lad$1.jsonl $f --threads=5 --kfreeze=23 --zero=1 --a=3.0304833 --b=-31.897561 >> $O/g_lad$1.log 2>&1; echo "D $d rc $? $(date -u +%H:%M:%S)"; done; }
st A "300 432 622 896" & a=$!; st B "360 519 747" & b=$!; wait $a $b; echo G5-END
