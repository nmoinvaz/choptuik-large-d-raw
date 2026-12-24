#!/bin/bash
# ok_check.sh [--mutate]: the converged test of walkn.sh, walk13.sh and rchain.sh on a planted "NOT converged" log: must refuse (exit 1) with
# --mutate off and accept a planted converged log; --mutate uses the old pattern, which accepts the failed log (exit 1 of this script)
P='^  converged;'; [ "$1" = "--mutate" ] && P='converged;'
printf '  it 3: ...\n    NOT converged; Delta 3.8\n' > /tmp/claude-1000/ok_fail.log
printf '  it 3: ...\n  converged; Delta 3.8\n' > /tmp/claude-1000/ok_pass.log
bad=0
grep -q "$P" /tmp/claude-1000/ok_pass.log || { echo "pass log refused"; bad=1; }
grep -q "$P" /tmp/claude-1000/ok_fail.log && { echo "failed log accepted"; bad=1; }
echo "ok_check: $([ $bad = 0 ] && echo PASS || echo FAIL)"; exit $bad
