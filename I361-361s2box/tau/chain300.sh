#!/bin/bash
export PATH=$HOME/.local/bin:/usr/bin:/bin; T=$HOME/Source/out-361s2box/tau
wait-arriba log --existing --pattern "f300 end" --interval 30s --timeout 5h $T/f300.rc > /dev/null 2>&1 || { mkdir -p $T/j300; echo "no f300 end
join300 end" >> $T/j300/j.rc; exit 1; }
bash $T/join300.sh
