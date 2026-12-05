#!/bin/bash
# make_pins.sh BRANCH_HP_DIR: writes the blob pins of win2/d100000_hats_win2.sh (tools, kill_tail.ps1) and of
# win2/start_d100000_hats.ps1 (the script), in that order, after checking that tools/ equals the branch's hp/ files.
# Run it from anywhere after any edit of a tool, kill_tail.ps1 or the script, then commit.
H=$(cd "$(dirname "$0")" && pwd); B=${1:?path of the wip/i1161-hats hp directory}
bl() { git hash-object --no-filters "$1"; }
for f in patch_hats.py patch_hats_check.py hats_resid.py hats_reconverge.py; do
  [ "$(bl $H/tools/$f)" = "$(bl $B/$f)" ] || { echo "tools/$f differs from $B/$f"; exit 1; }
done
S=$H/win2/d100000_hats_win2.sh; P=$H/win2/start_d100000_hats.ps1
python3 - "$S" "$(bl $H/tools/patch_hats.py)" "$(bl $H/tools/patch_hats_check.py)" "$(bl $H/tools/hats_resid.py)" \
  "$(bl $H/tools/hats_reconverge.py)" "$(bl $H/win2/kill_tail.ps1)" <<'PYEOF' || exit 1
import re, sys
p, *h = sys.argv[1:]
s = open(p).read()
s, n = re.subn(r"^P_PATCH=.*$", "P_PATCH=%s; P_CHECK=%s; P_RESID=%s; P_RECONV=%s; P_KILL=%s" % tuple(h), s, flags=re.M)
assert n == 1
open(p, "w").write(s)
PYEOF
bash -n $S || exit 1
python3 - "$P" "$(bl $S)" <<'PYEOF' || exit 1
import re, sys
p, h = sys.argv[1:]
s = open(p).read()
s, n1 = re.subn(r"if \(\$h -ne '[^']*'\)", "if ($h -ne '%s')" % h, s)
s, n2 = re.subn(r"blob (@PIN_SCRIPT@|[0-9a-f]{40})\)", "blob %s)" % h, s)
assert n1 == 1 and n2 == 1, (n1, n2)
open(p, "w").write(s)
PYEOF
grep -n '^P_' $S; grep -n "h -ne" $P
