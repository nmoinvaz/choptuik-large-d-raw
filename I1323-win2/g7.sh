export PYTHONUTF8=1 HP_HORIZON_RELAXED=1; cd /d/choptuik-forms-rate/hp; P=~/Source/venv-forms-rate/Scripts/python.exe; O=/d/choptuik-count-out; L=$O/lad23; date -u +%H:%M:%S
s=$1; t=$2; shift 2
for d in "$@"; do f=$(ls $L/release_ls_h*_D$d.0000.npz); l=$(awk -v d=$d '$1==d{print $2}' $O/starts2.txt); $P form_s_gamma.py run $O/g_lad$s.jsonl $f --threads=$t --kfreeze=23 --zero=lin --start=$l --dlam=2e-8 >> $O/g_lad$s.log 2>&1; echo "D $d rc $? $(date -u +%H:%M:%S)"; done; echo G7-END
