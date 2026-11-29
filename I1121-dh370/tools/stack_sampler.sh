#!/bin/bash
# stack_sampler.sh PID OUTFILE INTERVAL: eu-stack of every thread of PID each INTERVAL s, until PID exits; demangled by c++filt
pid=$1; out=$2; iv=${3:-15}
i=0
while kill -0 "$pid" 2>/dev/null; do
  { echo "## $i $(date -u +%T)"; eu-stack -p "$pid" 2>/dev/null | c++filt; } >> "$out"
  i=$((i + 1))
  sleep "$iv"
done
