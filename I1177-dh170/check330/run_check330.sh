#!/bin/bash
# #1177 third held-out check on dh170 (criteria.md): one form-S point of the pilot's recipe, seeded from the three nearest stored M 32 states.
# usage: run_check330.sh THREADS      (the pinned tools of I1177-mm5 are checked by blob before anything starts; run it under systemd-run)
{
T=${1:-6}
D=330.0
RAWD=/home/nathan/Source/choptuik-large-d-raw/I1177-dh170/check330
O=$RAWD/D$D
TOOLS=/home/nathan/Source/i1177-run/tools
IN=/home/nathan/Source/i1177-run/inputs_m32
export HP=/home/nathan/Source/choptuik-1177/hp SITE=/home/nathan/Source/site_A170 PY=/home/nathan/Source/choptuik-large-d-1058b/.venv/bin/python COMMIT=d40a9c62
export PYTHONDONTWRITEBYTECODE=1 KSTAR_CAP=${KSTAR_CAP:-12h}
SRC=$IN/release_ls_h13_D267.0000.npz,$IN/release_ls_h13_D300.0000.npz,$IN/release_ls_h13_D360.0000.npz
mkdir -p $O
for pair in ladder_new.sh:3039e5b9b92dc98280a0e9e52b55f71a00b6165d ladder_point2.sh:e0cf58809f062a6791e7d982369be5eaa57d97ad kstar_stage.sh:c524e441c6ea8deeb0416e12bcdd737e62363a85 kmax_rule.py:ea7e47764830fba3a851916e844ecb5511c89693; do
  f=${pair%%:*}; b=${pair##*:}
  [ "$(git hash-object $TOOLS/$f)" = "$b" ] || { echo "tool $f is not blob $b" >> $O/job.log; exit 9; }
done
for pair in release_ls_h13_D267.0000.npz:61285210a5b851d14ec448df90cdb6c14fee067c release_ls_h13_D300.0000.npz:04116df9000ed7b385f8761d852310e2b9e30f37 release_ls_h13_D360.0000.npz:572bc483fc379317b8c9bf0b64add16431ea4ad3; do
  f=${pair%%:*}; b=${pair##*:}
  [ "$(git hash-object $IN/$f)" = "$b" ] || { echo "seed $f is not blob $b" >> $O/job.log; exit 9; }
done
[ "$(git -C $HP rev-parse HEAD)" = "d40a9c628cf0452542aed296dccfcdd7d27f6497" ] || { echo "HP not at d40a9c62" >> $O/job.log; exit 9; }
[ "$(git hash-object $HP/ks_gate.py)" = "a91c7363c93ccb2355ea5b72a29f0f9c600cf4b7" ] || { echo "ks_gate.py not 3b3bfc60's" >> $O/job.log; exit 9; }
PYTHONPATH=$SITE:$HP $PY $RAWD/m32_guard.py $HP ${SRC//,/ } --control /home/nathan/Source/choptuik-large-d-raw-push/I1177-mm5/D255.05502977642467/tail/h13_M48.npz > $O/guard.log 2>&1 || { echo "m32_guard.py failed (seed not M 32, or its control read)" >> $O/job.log; exit 8; }
avail=$(awk '/MemAvailable/ {printf "%d", $2/1048576}' /proc/meminfo)
[ "$avail" -ge 12 ] || { echo "MemAvailable $avail GB under 12" >> $O/job.log; exit 9; }
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, D $D, threads $T, HP $HP (d40a9c62 + ks_gate 3b3bfc60), SITE $SITE, PY $PY, sources $SRC, MemAvailable $avail GB" >> $O/job.log
bash $TOOLS/ladder_new.sh $D 146 $T $O $SRC 0.7 48 23
rc=$?
echo "job rc $rc $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $O/job.log
exit $rc
}
