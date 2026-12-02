#!/usr/bin/env bash
# #542 pilot on dh170: selftest, then controls -> planted -> extras at D 55.0351 M 48 kf 23. Stops on a failed stage.
{
O=/home/nathan/Source/i542_out/I542-dh170
C=/home/nathan/Source/i542_code
V=/home/nathan/Source/choptuik-large-d-542/.venv/bin/python
export HP_DIR=/home/nathan/Source/choptuik-large-d-542/hp
mkdir -p "$O"
cd "$C"
stamp() { echo "=== $(date -u '+%F %T') UTC: $*"; }
stamp "pilot start; main $(git -C /home/nathan/Source/choptuik-large-d-542 rev-parse HEAD); hpkernel $($V -I -c 'import sys; sys.path.insert(0,"'$HP_DIR'"); import hpkernel; print(hpkernel.__file__)')"
stamp "selftest"
$V -I inst542dd.py selftest > "$O/selftest.log" 2>&1; rc=$?
stamp "selftest exit $rc"
if [ $rc -ne 0 ]; then stamp "STOP selftest"; exit 1; fi
timeout 7200 $V -I inst542dd.py run /home/nathan/Source/i542_code/spec_D55_pilot.json "$O/pilot_D55" --stages=controls,planted,extras --threads=8 > "$O/pilot_D55.log" 2>&1; rc=$?
stamp "pilot exit $rc (0 done, 2 control failed, 3 planted failed, 4 model check failed, 124 time cap)"
exit 0
}
