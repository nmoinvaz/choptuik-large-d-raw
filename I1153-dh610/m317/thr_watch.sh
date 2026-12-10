#!/bin/bash
# #1153: restarts the running march D at a call boundary when the thread count it should have changes (10 while a #1235 unit runs,
# 18 once none does) and has held for 3 min. The restart stops the D's unit within 5 min of a call's start and relaunches it from its checkpoint, so it
# loses at most that. Run as: systemd-run --user --unit=i1153thr bash thr_watch.sh
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/m317
prev=""; same=0
while true; do
  u=$(systemctl --user list-units 'i1153m317_*' --state=active --no-legend | awk '{print $1}' | head -1)
  if [ -n "$u" ]; then
    D=${u#i1153m317_}; D=${D%.service}; D="${D:0:1}.${D:1}"; O=$R/D$D
    have=$(awk '{print $2}' $O/threads_now.txt 2>/dev/null)
    if [ "$(systemctl --user list-units 'i1235*' --state=active --no-legend | wc -l)" -gt 0 ]; then want=10; else want=18; fi
    if [ "$want" = "$prev" ]; then same=$((same + 1)); else same=0; prev=$want; fi
    if [ -n "$have" ] && [ "$have" != "$want" ] && [ -s $O/args.txt ] && [ $same -ge 18 ]; then
      lg=$O/m317_D${D}0_M320.log
      if [ -e $lg ] && tail -1 $lg | grep -q "Newton call" && [ $(( $(date +%s) - $(stat -c %Y $lg) )) -lt 300 ]; then
        echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC D $D: threads $have -> $want, restart at the call boundary" >> $O/run.out
        systemctl --user stop $u; sleep 5; systemctl --user reset-failed $u 2>/dev/null
        read -r Z K3 < $O/args.txt
        systemd-run --user --unit=$u -p MemoryAccounting=yes bash $R/run_m317b.sh $D "$Z" $K3 > /dev/null 2>&1
      fi
    fi
  fi
  sleep 10
done
