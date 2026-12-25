cd ~/Source/out-1326n9; for f in "$@"; do echo "== $f"; grep -E "npz|step [+-]|exit|stopped|DONE|Trace|Error" $f.log | tail -5|cut -c1-175; done; date -u
