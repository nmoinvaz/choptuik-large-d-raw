# bash mk.sh SOL...: build the table from the nodes of these solutions (later folders win) and check it
cd /Users/nathan/Source/choptuik-1326n9; N=~/Source/out-1326n9/raw/I1326-ninth-mm5/newton/nodes; P=~/Source/venv-1128m/bin/python
dirs=(); for s in "$@"; do for d in $N/s$s $N/s${s}[a-h] $N/s${s}_m41* $N/s${s}_m49; do [ -f $d/nodes.csv ] && dirs+=($d); done; done
$P hp/delta_nodes.py --make "${dirs[@]}" || exit 1
$P hp/delta_nodes.py --check; echo rc=$?; $P hp/delta_nodes.py --check --mutate >/dev/null; echo mutate rc=$?; $P hp/delta_nodes.py --check --mutate=swap >/dev/null; echo swap rc=$?
