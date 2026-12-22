export PYTHONUTF8=1 HP_HORIZON_RELAXED=1; cd /d/choptuik-forms-rate/hp; P=~/Source/venv-forms-rate/Scripts/python.exe; O=/d/choptuik-count-out
$P form_s_gamma.py run $O/$1.jsonl $O/lad23/release_ls_h23_D3214.0000.npz --threads=5 $2 $3 --zero=lin --start=2.0009407842072983682 --dlam=2e-8 > $O/$1.log 2>&1; echo "$1 rc $? $(date -u +%H:%M:%S)"
