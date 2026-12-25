# push.sh FOLDER: adds ~/Source/rtc-pack/FOLDER to the raw-data repository's main from its own sparse clone
set -e
F=$1; C=~/Source/rtc-raw-push; U=git@github.com:nmoinvaz/choptuik-large-d-raw.git
if [ ! -d $C ]; then
  git clone -q --filter=blob:none --no-checkout --depth 1 $U $C; cd $C
  git sparse-checkout set --no-cone '/*.*' '/RAW_DATA_REPO' '/*/README.md' '/.gitattributes'
  git checkout -q main
fi
cd $C; git sparse-checkout add "/$F/"
git pull -q --rebase
echo "folders $(ls -d */ | wc -l), index rows before $(grep -c '^|' INDEX.md)"
mkdir -p $F; cp -a ~/Source/rtc-pack/$F/. $F/
python3 make_index.py; git diff --stat -- INDEX.md
lost=$(git diff --numstat -- INDEX.md | awk '{print $2 + 0}')
[ "${lost:-0}" -le "${2:-0}" ] || { echo "the index would lose rows: stopped"; exit 1; }
git add $F INDEX.md; git config user.email
find $F -size +89M | grep . && { echo "a file over 89 MB: stopped"; exit 1; }
git commit -q -m "$F: ${3:-add logs, states and vectors of the RT mode runs}"
git pull -q --rebase; git push -q origin HEAD:main; git log --oneline -1; git status -sb | head -2
echo "pushed $F"
