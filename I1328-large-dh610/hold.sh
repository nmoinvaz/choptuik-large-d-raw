#!/bin/bash
# hold.sh CMD...: CMD while this session's own running rtshoot-n is stopped; one already stopped is left as it is
pid=$(pgrep -f 'bin/rtshoot-[a-z0-9]* newton st/' | while read p; do [[ $(readlink /proc/$p/cwd) = */out-1328d && $(cat /proc/$p/comm) = rtshoot* && $(cut -d' ' -f3 /proc/$p/stat) != T ]] && echo $p; done)
[ -n "$pid" ] && kill -STOP $pid
"$@"; rc=$?
[ -n "$pid" ] && kill -CONT $pid
exit $rc
