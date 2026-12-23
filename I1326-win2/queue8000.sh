#!/bin/bash
# starts pilot8000.sh when the search at D 1291 has its verdict (or after 9 h); its log is queue8000.log
{
cd "$(dirname "$0")"
echo "waiting $(date -u '+%m-%d %H:%M:%S')" > queue8000.log
wait-arriba log --existing --pattern '^VERDICT' --interval 60s --misses 60 --timeout 9h second_D1291/run.log > /dev/null 2>&1
echo "wait rc $? $(date -u '+%m-%d %H:%M:%S') $(grep '^VERDICT' second_D1291/run.log)" >> queue8000.log
bash pilot8000.sh >> queue8000.log 2>&1
echo "pilot8000 rc $? $(date -u '+%m-%d %H:%M:%S')" >> queue8000.log
exit
}
