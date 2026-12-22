O=$1; n=$2; shift 2; F=$O/tables_K13_J800_d75.json; F17=$O/tables_K17_J300_d75.json
a=("${@/#F17/$F17}"); a=("${a[@]/#F13/$F}")
gtimeout 110 nice -n 10 /Users/nathan/venv-314/bin/python -I route3_abs.py "${a[@]}" > $O/$n.log 2>&1; echo "$n rc $? | $(tail -n 1 $O/$n.log | cut -c1-140)"
