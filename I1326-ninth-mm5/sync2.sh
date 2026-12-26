# bash sync2.sh "msg": commit the raw folder from a second worktree, so the live folder is never rewritten under a running job
source ~/Source/out-1326n9/env.sh; O=~/Source/out-1326n9; R=$O/raw; W=$O/rawpush
cd $R; git fetch -q origin || exit 1
if [ ! -d $W ]; then git worktree add -q --no-checkout --detach $W origin/main || exit 1; cd $W; git sparse-checkout init --no-cone >/dev/null; git -C $R sparse-checkout list > /dev/null; cp "$(git -C $R rev-parse --git-path info/sparse-checkout | sed "s|^\([^/]\)|$R/\1|")" "$(git rev-parse --git-path info/sparse-checkout)"; git checkout -q; fi
cd $W; git reset -q --hard origin/main || exit 1
cp $O/*.log $O/*.sh $O/*.py $R/I1326-ninth-mm5/
rsync -a --exclude '*.part' --exclude '*.in' $R/I1326-ninth-mm5/ $W/I1326-ninth-mm5/
python3 make_index.py >/dev/null && git add I1326-ninth-mm5 INDEX.md && git commit -qm "I1326-ninth-mm5: ${1:-progress}" && git push -q origin HEAD:main; echo rc=$?; git log --oneline -1; git config user.email; git show --stat HEAD | tail -1; git show HEAD:INDEX.md | wc -l
