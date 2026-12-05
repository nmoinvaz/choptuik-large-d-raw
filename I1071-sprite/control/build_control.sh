#!/usr/bin/env bash
# Rebuilds the planted control in a fresh shared clone.  usage: build_control.sh SRC_GIT_DIR DEST
# SRC_GIT_DIR: the object store of ~/w1071 (`git -C ~/w1071 rev-parse --git-common-dir`); it must hold origin/main at 5f6039a5.
set -euo pipefail
SRC=$1; DEST=$2; HERE=$(cd "$(dirname "$0")" && pwd)
git clone -q --shared --no-checkout "$SRC" "$DEST"
cd "$DEST"
git fetch -q "$SRC" '+refs/remotes/origin/main:refs/remotes/origin/main'
BASE=7f8dce1f                      # a main commit: hp/freezing_cut.py and its csv, new files
git checkout -q -b ctl/1071-control "$BASE^"
cp "$HERE/CTL_1071_NEW.md" notes/CTL_1071_NEW.md
git add notes/CTL_1071_NEW.md
git commit -q -m "CTL_1071_NEW.md: a planted finding absent from main (control, #1071)"
git cherry-pick -n "$BASE" >/dev/null
python3 -I - <<'PY'
p = 'hp/freezing_cut.py'
s = open(p).read()
for a, b in [("Freeing them moves Delta by c(13) = Delta(kfreeze 13) - Delta(no cut), about 1e-15, which the rows' err",
              "Releasing them shifts Delta by c(13) = Delta(kfreeze 13) - Delta(no cut), roughly 1e-15, which the rows' err"),
             ("between the measured D the cut is not computed.", "between the measured D the cut is interpolated, not computed."),
             ("RAWDIR is a clone of the raw-data repository", "RAWDIR is a local clone of the raw-data repository")]:
    assert a in s
    s = s.replace(a, b)
open(p, 'w').write(s)
PY
git add -A
git commit -q -m "hp: tabulate the freezing cut's size at D 68, 70.1 and 73 (control: cherry-picked from main with 3 wording edits)"
for spec in "ctl/1071-mut10:10" "ctl/1071-mut4:4"; do
  br=${spec%%:*}; ev=${spec##*:}
  git checkout -q -b "$br" "$BASE^"
  git cherry-pick -n "$BASE" >/dev/null
  python3 -I "$HERE/../scripts/mk_mut.py" hp/freezing_cut.py "$ev"
  git add -A
  git commit -q -m "hp: tabulate the freezing cut's size (control: every ${ev}th token replaced)"
done
git checkout -q -b ctl/1071-plain "$BASE^"
git cherry-pick "$BASE" >/dev/null
git checkout -q ctl/1071-control
for b in ctl/1071-control ctl/1071-mut10 ctl/1071-mut4 ctl/1071-plain; do echo "## git cherry origin/main $b"; git cherry origin/main "$b"; done
