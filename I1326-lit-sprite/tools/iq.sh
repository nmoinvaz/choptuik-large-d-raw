#!/bin/bash
# usage: iq.sh "<inspire query>" [size]; prints arxiv, first author, year, title; logs the query
q="$1"; n="${2:-50}"
echo "INSPIRE: $q" >> ~/out1326lit/read_log.md
curl -sS -m 60 -G "https://inspirehep.net/api/literature" --data-urlencode "q=$q" --data-urlencode "size=$n" --data-urlencode "sort=mostrecent" --data-urlencode "fields=titles,authors.full_name,arxiv_eprints,earliest_date,citation_count" | jq -r '"total \(.hits.total)", (.hits.hits[] | "\(.metadata.arxiv_eprints[0].value // "-")\t\(.metadata.earliest_date[0:4])\t\(.metadata.authors[0].full_name)\t\(.metadata.titles[0].title)\t[\(.metadata.citation_count)]")'
