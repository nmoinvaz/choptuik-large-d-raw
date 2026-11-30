#!/bin/bash
# push_air.sh FILE DESTDIR: copy a small file to macbook-air-m3 in 60 kB chunks (hc exec has no file copy); verifies the sha256
f=$1; d=$2; b=$(basename "$f")
tmp=$(mktemp -d); split -b 60000 "$f" "$tmp/c_"
hc exec --on macbook-air-m3 -- zsh -lc "mkdir -p $d && : > $d/$b.b64" 2>&1 | grep -v direnv
for c in "$tmp"/c_*; do
  s=$(base64 < "$c" | tr -d '\n')
  hc exec --on macbook-air-m3 -- zsh -lc "echo '$s' >> $d/$b.b64" 2>&1 | grep -v direnv
done
hc exec --on macbook-air-m3 -- zsh -lc "cd $d && base64 -d < $b.b64 > $b 2>/dev/null || base64 -D < $b.b64 > $b; shasum -a 256 $b | cut -c1-16" 2>&1 | grep -v direnv
echo "local $(shasum -a 256 "$f" | cut -c1-16)"
mv "$tmp" ~/.Trash/push_air_$$ 2>/dev/null
