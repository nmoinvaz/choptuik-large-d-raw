#!/bin/bash
# usage: cm.sh "<title>" "<body>"  (body is wrapped at 72 by fmt)
cd ~/Source/choptuik-1071n || exit 1
t=$1; body=$2
if [ ${#t} -gt 72 ]; then echo "TITLE TOO LONG ${#t}: $t"; exit 1; fi
printf '%s\n\n%s\n' "$t" "$(printf '%s' "$body" | fmt -w 72)" > /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad/n1071/msg.txt
git commit -q -F /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad/n1071/msg.txt && git log -1 --format='%h %an <%ae> %s' && git log -1 --format=%B | tail -n +3
