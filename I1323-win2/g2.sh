export PYTHONUTF8=1; cd /d/choptuik-forms-rate/hp; P=~/Source/venv-forms-rate/Scripts/python.exe; O=/d/choptuik-count-out; L=$O/lad; date -u +%H:%M:%S
$P form_s_gamma.py run $O/g_D1000.jsonl $L/release_ls_h31_D1000.0000.npz --threads=10 --zero=1 > $O/g_D1000.log 2>&1 & a=$!
$P form_s_gamma.py run $O/g_D250_zero.jsonl $L/release_ls_h31_D250.0000.npz --threads=3 --zero=1 --dlam=2e-3 > $O/g_D250_zero.log 2>&1 & b=$!
$P form_s_gamma.py run $O/g_D250_kf23.jsonl $L/release_ls_h31_D250.0000.npz --threads=3 --kfreeze=23 > $O/g_D250_kf23.log 2>&1 & c=$!
$P form_s_gamma.py run $O/g_D250_p2.jsonl $L/release_ls_h31_D250.0000.npz --threads=2 --parts=2 > $O/g_D250_p2.log 2>&1 & d=$!
$P form_s_gamma.py run $O/g_D250_slave.jsonl $L/release_ls_h31_D250.0000.npz --threads=3 --mutate=slave > $O/g_D250_slave.log 2>&1 & e=$!
wait $b; echo "zero rc $?"; wait $c; echo "kf23 rc $?"; wait $d; echo "p2 rc $?"; wait $e; echo "slave rc $?"; date -u +%H:%M:%S; echo G250-END; wait $a; echo "D1000 rc $?"; date -u +%H:%M:%S; echo G1000-END
