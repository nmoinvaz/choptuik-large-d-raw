export PYTHONUTF8=1 HP_HORIZON_RELAXED=1; cd /d/choptuik-forms-rate/hp; P=~/Source/venv-forms-rate/Scripts/python.exe; O=/d/choptuik-count-out; L=$O/lad; date -u +%H:%M:%S
$P form_s_gamma.py run $O/g_D1000_kf23.jsonl $L/release_ls_h31_D1000.0000.npz --threads=7 --kfreeze=23 --zero=1 --dlam=2e-3 > $O/g_D1000_kf23.log 2>&1 & a=$!
$P form_s_gamma.py run $O/g_D250_kf19.jsonl $L/release_ls_h31_D250.0000.npz --threads=2 --kfreeze=19 > $O/g_D250_kf19.log 2>&1 & b=$!
$P form_s_gamma.py run $O/g_D250_kf15.jsonl $L/release_ls_h31_D250.0000.npz --threads=1 --kfreeze=15 > $O/g_D250_kf15.log 2>&1 & c=$!
wait $b; echo "kf19 rc $?"; wait $c; echo "kf15 rc $?"; date -u +%H:%M:%S; echo KF-END; wait $a; echo "D1000 kf23 rc $?"; date -u +%H:%M:%S; echo G4-END
