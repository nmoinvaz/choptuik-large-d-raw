#!/bin/bash
# push_loop_audit_long.sh: pushes audit-long every 20 min when results/ or new/ changed, and once more after audit.done.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
L=/d/choptuik-i1098-raw-live/I1158-win2/audit-long
last=""
while true; do
  fin=0; [ -e $L/audit.done ] && fin=1
  cur=$(cd $L && ls -R results new 2>/dev/null | md5sum)
  if [ "$cur" != "$last" ] || [ $fin = 1 ]; then
    n=$(ls $L/results 2>/dev/null | wc -l)
    bash $L/tools/push_audit_long.sh "I1158-win2/audit-long: $n of 14 units have a result" >> $L/push_loop.out 2>&1
    last=$cur
  fi
  [ $fin = 1 ] && break
  sleep 1200
done
exit 0
