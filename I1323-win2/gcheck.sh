export PYTHONUTF8=1; cd /d/choptuik-forms-rate/hp; P=~/Source/venv-forms-rate/Scripts/python.exe; O=/d/choptuik-count-out; date -u +%H:%M:%S
A=data/bench_variants/states/bench_D30.0688_M32.npz
$P form_s_gamma.py check $A --threads=5 > $O/g_check.log 2>&1 & p1=$!
$P form_s_gamma.py check $A --threads=5 --mutate=slave > $O/g_check_mut.log 2>&1 & p2=$!
$P form_s_gamma.py run $O/g_D250.jsonl $O/lad/release_ls_h31_D250.0000.npz --threads=6 > $O/g_D250.log 2>&1 & p3=$!
wait $p1; echo "check rc $?"; wait $p2; echo "check --mutate=slave rc $?"; wait $p3; echo "D250 rc $?"; date -u +%H:%M:%S; echo G-END
