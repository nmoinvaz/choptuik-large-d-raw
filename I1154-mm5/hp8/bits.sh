#!/bin/bash
# #1154 amendment 6, the bit check before (c): fs_bits.py on the stored M 32 state with the before build (site, aefece8b)
# and the after build (site_m8, 6415a52e), then compare. Starts when build8b.sh has ended.
{
set -u
R=$HOME/Source/i1154c; W=$HOME/Source/choptuik-i1154; O=$HOME/Source/choptuik-large-d-raw/I1154-mm5/hp8
PY=$HOME/venv-314/bin/python
t() { date -u '+%F %H:%M:%S'; }
while ! grep -q "^end\|exit [1-9]\|not started\|failed" $R/logs/build8b_exits.txt 2>/dev/null; do sleep 30; done
mkdir -p $O
grep -q "^end" $R/logs/build8b_exits.txt || { echo "after build failed $(t)" > $O/bits_exits.txt; exit 2; }
git -C $W fetch -q origin wip/i1154-xi && git -C $W checkout -q --detach cee8c415 || { echo "checkout failed" > $O/bits_exits.txt; exit 2; }
echo "start $(t), scripts at $(git -C $W rev-parse --short=8 HEAD)" > $O/bits_exits.txt
cat $R/logs/site.txt $R/logs/site_m8.txt > $O/bits_sites.txt
cd $W/hp/trackb2 || exit 2
export RAYON_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for tag in before after; do
  site=$R/site; [ $tag = after ] && site=$R/site_m8
  PYTHONPATH=$site:$R/site_md nice -n 10 $PY fs_bits.py run --state=$R/inputs/m32_release_ls_h13_D1000.0000.npz \
    --out=$O/bits_$tag.json > $O/bits_$tag.log 2>&1
  echo "$tag exit $? $(t)" >> $O/bits_exits.txt
done
$PY fs_bits.py compare $O/bits_before.json $O/bits_after.json > $O/bits_compare.txt 2>&1
echo "compare exit $? $(t)" >> $O/bits_exits.txt
exit 0
}
