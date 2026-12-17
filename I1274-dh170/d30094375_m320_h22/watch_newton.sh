#!/bin/bash
# stops unit $1 before the factor when a Newton line of log $2 ends above 1e-26 (bar $3, default 1e-26); notes it in $4
U=$1; L=$2; BAR=${3:-1e-26}; P=$4
while systemctl --user is-active -q $U; do
  bad=$(grep -E "newton [0-9]+: \|F\| " $L 2>/dev/null | awk -v bar=$BAR '{for(i=1;i<=NF;i++) if($i=="->"){v=$(i+1); sub(",","",v); if(v+0>bar+0){print $0; exit}}}')
  if [ -n "$bad" ]; then
    echo "$(date -u '+%H:%M:%S') Newton above $BAR: $bad; stopping $U" >> $P; systemctl --user stop $U; exit 3
  fi
  sleep 20
done
