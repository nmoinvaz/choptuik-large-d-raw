#!/bin/bash
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-forms-rate
export CARGO_BUILD_JOBS=4
OUT=C:/Users/nathan/Source/out-1326c; cd C:/Users/nathan/Source/choptuik-1326c
date -u '+start %F %H:%M'
sed "s/ --offline//" hp/modecount_build.sh > $OUT/mcb_online.sh; cp $OUT/mcb_online.sh hp/mcb_online_tmp.sh; bash hp/mcb_online_tmp.sh; rm -f hp/mcb_online_tmp.sh
echo "exit $?"
date -u '+end %F %H:%M'
