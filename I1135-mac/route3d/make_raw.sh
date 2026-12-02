#!/bin/bash
# Copy route3d's files into the raw clone's I1135-mac/route3d/ (README_raw.md as README.md).
{
set -e
SRC=/Users/nathan/Source/choptuik-1135/lean/scratch1135/route3d
DST=/Users/nathan/Source/choptuik-1135/lean/scratch1135/raw/I1135-mac/route3d
mkdir -p "$DST"
cd "$SRC"
for f in *; do
  case "$f" in
    zk_before.lean|README_raw.md|post_close.md|t5_msg.txt|make_raw.sh|__pycache__) ;;
    *) cp -p "$f" "$DST/" ;;
  esac
done
cp -p README_raw.md "$DST/README.md"
cp -p make_raw.sh "$DST/"
ls "$DST" | wc -l
exit
}
