#!/bin/bash
# waits for the win build (done file, or a failed exit), then runs the profile list a1 through prof370.sh
R=$HOME/Source/i1119
while [ ! -e $R/raw/build_win_done.txt ]; do
  if [ -e $R/raw/build_win/exit.txt ] && ! grep -q '^exit 0' $R/raw/build_win/exit.txt; then echo "win build failed" >> $R/raw/status_prof.log; exit 1; fi
  [ -e $R/raw/build_win/exit.txt ] && grep -q "equals" $R/raw/build_win/exit.txt && { echo "win build reused artifacts" >> $R/raw/status_prof.log; exit 1; }
  sleep 20
done
exec bash $R/prof370.sh $R/prof370_a1.txt
