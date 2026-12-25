#!/bin/bash
# copy outputs into the raw folder, commit and push
O=/Users/nathan/Source/out-361low2; R=/Users/nathan/Source/choptuik-large-d-raw-push; D=$R/I361-box-lower2-macm3
mkdir $O/.backup.lock 2>/dev/null || { echo "another backup runs"; exit 0; }; trap 'rmdir $O/.backup.lock' EXIT
mkdir -p $D/logs $D/diag
cp $O/*.json.gz $O/forecast.md $O/*.sh $D/
cp $O/logs/* $D/logs/; cp $O/diag/* $D/diag/
for d in $O/box_r* $O/cover; do [ -d $d ] && mkdir -p $D/$(basename $d) && cp $d/* $D/$(basename $d)/; done
cp -R $O/old_program $D/
cd $R && python3 make_index.py > /dev/null && git add I361-box-lower2-macm3 INDEX.md || exit 1
git diff --cached --quiet && { echo "nothing new"; exit 0; }
m="I361-box-lower2-macm3: ${1:-records and logs}"
git commit -qm "$m" 2>/dev/null || git -c user.signingkey=$HOME/.ssh/github-sign.pub commit -qm "$m" || exit 1
git pull -q --rebase origin main && git push -q origin HEAD:main && git log --oneline -1
