#!/bin/bash
# rustc working set against minutes since a build start, from the alert-only sampler's mem.log
# usage: rustc_ws.sh mem.log "YYYY-MM-DD HH:MM:SS" "YYYY-MM-DD HH:MM:SS"   (build start, build end)
awk -v a="$2" -v b="$3" '($1" "$2)>=a && ($1" "$2)<=b && $6=="rustc_max_ws" {
  split($2,t,":"); s=t[1]*3600+t[2]*60+t[3]; if(!s0) s0=s
  m=(s-s0)/60; if (m>=mm) { printf "%5.1f min  free %5.1f GB  rustc max ws %5.1f GB\n", m, $4, $7; mm=m+1 } ; if ($7>mx) mx=$7; if ($4<mf||!mf) mf=$4 }
  END { printf "max rustc working set %.1f GB, lowest free RAM %.1f GB\n", mx, mf }' "$1"
