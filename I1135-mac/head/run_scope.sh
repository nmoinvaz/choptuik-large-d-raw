#!/bin/bash
# Scoping runs for the head enclosures in Lean, each logged: digits lost to omega's radius, where B7's closed form
# meets Lambda_head, the recursion's op count per plan, and the kernel cost of fixed-point ball ops.
{
cd /Users/nathan/Source/choptuik-1135/lean/scratch1135/head || exit 1
PY=/Users/nathan/venv-314/bin/python
date -u '+%Y-%m-%d %H:%M start'
nice -n 10 $PY prec_probe2.py > prec_probe2.log 2>&1; echo "prec_probe2 exit $?"
nice -n 10 $PY g_split.py > g_split.log 2>&1; echo "g_split exit $?"
./microF.sh > microF.log 2>&1; echo "microF exit $?"
date -u '+%Y-%m-%d %H:%M done'
exit
}
