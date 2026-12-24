#!/bin/bash
# usage: fetch.sh <arxiv-id>  -> ~/out1326lit/src/<id with / -> _>/all.tex (or all.txt from pdf), logs sha256
id="$1"; d=~/out1326lit/src/${id//\//_}; mkdir -p "$d"; cd "$d" || exit 1
curl -sS -m 60 -L -o src.bin "https://arxiv.org/e-print/$id" || { echo "fail $id"; exit 1; }
t=$(file -b src.bin)
case "$t" in
 gzip*) if tar tzf src.bin >/dev/null 2>&1; then mkdir -p x; tar xzf src.bin -C x; find x -name '*.tex' -print0 | sort -z | xargs -0 cat > all.tex; else gunzip -c src.bin > all.tex; fi;;
 *PDF*) pdftotext -layout src.bin all.txt 2>/dev/null || echo "pdf only";;
 *) cp src.bin all.tex;;
esac
echo "$id $(sha256sum src.bin | cut -c1-16) type=[$t] tex=$(wc -c < all.tex 2>/dev/null) txt=$(wc -c < all.txt 2>/dev/null)" | tee -a ~/out1326lit/read_log.md
