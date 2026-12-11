#!/bin/bash
# send_retry.sh FILE : send FILE's text to t5, retrying every 60 s for up to 2 h
F=$1; [ -s "$F" ] || exit 1
for i in $(seq 1 120); do
  out=$(hc send nathans-macbook-air-m5-3/t5 "$(cat $F)" 2>&1)
  case "$out" in *'"started":true'*) echo "sent $(date -u '+%H:%M') try $i"; exit 0;; esac
  sleep 60
done
echo "gave up"; exit 1
