{
cd /Users/nathan/Source/choptuik-1135/lean
echo "$(date -u '+%Y-%m-%d %H:%M') start $(git rev-parse HEAD)"
LEAN_NUM_THREADS=2 /usr/bin/time -p timeout 3000 nice -n 10 lake env sh -c 'LEAN_PATH=/Users/nathan/Source/choptuik-1135/lean/scratch1135/olean:$LEAN_PATH lean scratch1135/head/dump/Dump.lean'
echo "exit $?"
echo "$(date -u '+%Y-%m-%d %H:%M') done"
exit
}
