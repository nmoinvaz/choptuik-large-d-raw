ls /Users/nathan/Source/out-1326law/ /Users/nathan/Source/out-1326law/up25 /Users/nathan/Source/out-1326law/s21 2>/dev/null | head -60
cd ~/Source/out-1326n9/raw; git fetch -q origin; git ls-tree -r --name-only origin/main I1326-law-mm5 | head -40
for f in /Users/nathan/Source/out-1326law/*/n[1-4].txt /Users/nathan/Source/out-1326law/*/n[1-4]_M*.txt; do [ -f $f ] && echo "$f $(head -1 $f)"; done | head -30
