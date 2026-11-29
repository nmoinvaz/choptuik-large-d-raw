#!/bin/bash
for d in $HOME/Source/choptuik-large-d-raw $HOME/Source/choptuik-large-d-raw-mm5; do
  echo "== $d"
  (cd $d && git log -1 --format=%h_%cs && find . -maxdepth 6 \( -name 'release_ls_h*_D6666*' -o -name 'release_ls_h*_D1291*' \) -not -path './.git/*' | head)
done
ls $HOME/Source/choptuik-large-d-raw/I1098-mac-a 2>&1 | head -5
