#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1107 || exit 1
O=/private/tmp/claude-501/-Users-nathan-Source-choptuik-1107/efa9df70-4980-4a41-845d-f2d4b0f9a589/scratchpad/jt3
nice -n 10 /Users/nathan/venv-314/bin/python hp/i1107/negn_march.py jump $O --e -0.008064516129032258 --deg 6 --src hpraw,start \
  --procs 2 --it 12 --tol 1e-24 > $O/jump.log 2>&1
exit
}
