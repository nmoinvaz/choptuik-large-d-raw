#!/bin/bash
# usage: bib.sh id... ; prints INSPIRE record (authors, title, journal, year, DOI)
for id in "$@"; do
 curl -sS -m 30 -G "https://inspirehep.net/api/literature" --data-urlencode "q=arxiv:$id" --data-urlencode "fields=titles,authors.full_name,publication_info,dois,arxiv_eprints,earliest_date" | jq -r --arg id "$id" '.hits.hits[0].metadata | "\($id) | \([.authors[:4][].full_name]|join("; ")) (\(.authors|length) au) | \(.titles[0].title) | \(.publication_info[0] // {} | "\(.journal_title // "-") \(.journal_volume // "") \(.artid // .page_start // "") (\(.year // ""))") | \(.dois[0].value // "-") | \(.earliest_date)"'
done
