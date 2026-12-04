#!/bin/bash
# run_checks.sh: the comment's general requirement on the 34 rows, at main 983dd23b (D:/choptuik-i1158w, clean):
#   control_compare.py: per-file identity and one-digit mutation controls on this batch's outputs (a mutated equal file must say `differs`)
#   check_numbers.py --selftest and check_links.py: the repository's own checks (this task changes no repository file)
# Output in audit-long/checks/. Exit codes in checks/exit_codes.txt.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONUTF8=1
L=/d/choptuik-i1098-raw-live/I1158-win2/audit-long
PYW=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
C=$L/checks
echo "start $(date -u '+%F %T') UTC, checkout $(git -C /d/choptuik-i1158w rev-parse HEAD)" > $C/checks.out
cd $L/tools && $PYW -u control_compare.py units_w.py D:/choptuik-i1098-raw-live/I1158-win2/audit-long --stored=D:/choptuik-i1158w/solver/proof > $C/control_compare.out 2>&1
echo "control_compare.py $?" >> $C/exit_codes.txt
cd /d/choptuik-i1158w
$PYW -u check_numbers.py --selftest > $C/check_numbers_selftest.out 2>&1
echo "check_numbers.py --selftest $?" >> $C/exit_codes.txt
$PYW -u check_links.py > $C/check_links.out 2>&1
echo "check_links.py $?" >> $C/exit_codes.txt
$PYW -u check_links.py --selftest > $C/check_links_selftest.out 2>&1
echo "check_links.py --selftest $?" >> $C/exit_codes.txt
echo "done $(date -u '+%F %T') UTC" >> $C/checks.out
touch $C/checks.done
