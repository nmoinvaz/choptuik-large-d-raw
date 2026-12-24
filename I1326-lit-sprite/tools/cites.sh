#!/bin/bash
# usage: cites.sh <arxiv-id> <name>: writes ~/out1326lit/insp/<name>.json (papers citing it) and prints list
cd ~/out1326lit/insp
r=$(curl -sS -m 30 -G "https://inspirehep.net/api/literature" --data-urlencode "q=arxiv:$1" --data-urlencode "fields=control_number" | jq -r '.hits.hits[0].metadata.control_number')
curl -sS -m 60 -G "https://inspirehep.net/api/literature" --data-urlencode "q=refersto:recid:$r" --data-urlencode "size=${3:-250}" --data-urlencode "fields=titles,authors.full_name,arxiv_eprints,publication_info,control_number" -o "$2.json"
echo "$1 recid=$r total=$(jq -r .hits.total $2.json)" | tee -a ~/out1326lit/read_log.md
jq -r '.hits.hits[] | "\(.metadata.arxiv_eprints[0].value // "-")\t\(.metadata.authors[0].full_name)\t\(.metadata.titles[0].title)"' $2.json
