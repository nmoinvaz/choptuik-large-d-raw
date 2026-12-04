#!/bin/bash
# kstar_stage.sh v5 against stub tools (#1098): D 50000's floor-stopped h15, with the real release_ls.jsonl as TAILDIR's.
# The stubs stand in for form_s.py (release_ls) and octo_corrector (load_o, delta_digits); the stage script, its guard and
# kstar_summary.py are the real ones. Four runs:
#   v5, re-converge starts at the tail's |F|     : exit 0, kstar.json F_before 4.2347e-58 (Delta floor record), reconv true
#   v5, re-converge starts at 1e-50 (> 100 x fb)  : exit 6, the guard fires (control)
#   v4 (the script that failed), same stub as 1   : exit 4, "no release record of h15" (control: the failure reproduces)
#   v5 on a tail with h15's records removed       : exit 4 (control: no h15 record still stops the stage)
#
#     kstar_stage_stub_test.sh TOOLS TAIL_JSONL SCRATCH [V4_STAGE]
TOOLS=$1; TJ=$2; W=$3; V4=$4
PY=${PY:-$HOME/venv-314/bin/python}
rm -rf $W && mkdir -p $W/tail $W/hp $W/site
cp $TJ $W/tail/release_ls.jsonl
for n in h15 h23; do echo x > $W/tail/release_ls_${n}_D50000.0000.npz; done
cat > $W/site/octo_corrector.py <<'EOF'
def load_o(p):
    return None, {}
def delta_digits(z, n):
    return "1.644101239472611795919200086184827708253"
EOF
cat > $W/hp/form_s.py <<'EOF'
import json, os, sys
a = sys.argv
out = a[3]
f0 = float(os.environ["STUB_F0"])
with open(os.path.join(out, "release_ls.jsonl"), "w") as fh:
    fh.write(json.dumps(dict(harm=15, outer=0, F=f0, accepted=True, F_new=1e-70, Delta="1.644101239472611795919200086184827708254")) + "\n")
    fh.write(json.dumps(dict(harm=15, outer=1, F=1e-70, done=True, released_by="residual and dDelta")) + "\n")
EOF
echo "gain_qd 2.868015e+33 F_od 1.477441e-12" > $W/gain.log
run() {  # name stage stub_F0 taildir
  local o=$W/out_$1; mkdir -p $o; cp $W/gain.log $o/gain.log
  STUB_F0=$3 HP=$W/hp SITE=$W/site PY=$PY bash $2 $4 $o 2 > $W/$1.out 2>&1
  echo "$1: exit $?; $(tail -1 $o/run.log | cut -c1-150)"
}
run v5_ok $TOOLS/kstar_stage.sh 4.2e-58 $W/tail
python3 -c "
import json; k = json.load(open('$W/out_v5_ok/kstar.json'))
print('  kstar.json:', {x: k[x] for x in ('F_before', 'F_before_record', 'bound_before', 'reconv', 'released', 'F_after')})"
run v5_guard $TOOLS/kstar_stage.sh 1e-50 $W/tail
[ -n "$V4" ] && run v4_control $V4 4.2e-58 $W/tail
mkdir -p $W/tail_no15 && grep -v '"harm": 15' $W/tail/release_ls.jsonl > $W/tail_no15/release_ls.jsonl
cp $W/tail/*.npz $W/tail_no15/
run v5_no15 $TOOLS/kstar_stage.sh 4.2e-58 $W/tail_no15
