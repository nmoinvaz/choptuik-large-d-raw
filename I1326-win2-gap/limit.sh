#!/bin/bash
# run limit.ps1 once a minute until gap 2's run is done
L=/d/choptuik-gapcount-out/gap2.log
until wait-arriba log $L -p '^== done gap 2' --existing --timeout 60s > /dev/null 2>&1; do
  powershell.exe -NoProfile -File D:/choptuik-gapcount-out/limit.ps1
done
echo "== limit done $(date -u +%H:%M:%S)"
