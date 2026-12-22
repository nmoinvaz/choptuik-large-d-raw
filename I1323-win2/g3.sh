export PYTHONUTF8=1; cd /d/choptuik-forms-rate/hp; P=~/Source/venv-forms-rate/Scripts/python.exe; O=/d/choptuik-count-out; L=$O/lad; date -u +%H:%M:%S
$P form_s_gamma.py run $O/g_D250_zkf23.jsonl $L/release_ls_h31_D250.0000.npz --threads=3 --zero=only --kfreeze=23 > $O/g_D250_zkf23.log 2>&1 & a=$!
$P form_s_gamma.py run $O/g_D250_zkt.jsonl $L/release_ls_h31_D250.0000.npz --threads=3 --zero=1 --dkt=8 > $O/g_D250_zkt.log 2>&1 & b=$!
wait $a; echo "zkf23 rc $?"; wait $b; echo "zkt rc $?"; date -u +%H:%M:%S; echo G3-END
