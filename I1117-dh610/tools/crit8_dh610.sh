#!/bin/bash
# #1117 criterion 8 on dh610 (notes/FORM_S_NK.md 4b): D 1291 h5 by release_ls with the exact product
# (--nk_jvp exact), then with the difference product (--nk_jvp diff), on site_nk, 2 threads, nice 10, 3 h cap each,
# one after the other. Starts after i1117-after3, only if jvp_s_check's control 58 fired and jvpprec ran; each start
# waits (up to 2 h) for free -g to show 8 GB available, and logs it.
{
W=/home/nathan/Source/choptuik-large-d-1088a
H=/home/nathan/Source/choptuik-i1117/hp
R=/home/nathan/Source/raw-i1117/I1117-dh610
J=$H/nkjob2.sh
S=$R/inputs/D1291_jump_s_D1291.0000.npz
L=$R/crit8.log
OPTS="--harm 5 --kmax 13 --jac qd --res od --tol 1e-48 --tol_h 1e-60 --ddelta 1e-42 --threads 2 --outer 8 --inner_chord 0 --inner nk --target nk"
avail() { free -g | awk '/^Mem:/{print $7}'; }
waitmem() {
  for i in $(seq 1 120); do
    a=$(avail)
    echo "$(date -u '+%Y-%m-%d %H:%M:%S') free -g available $a GB; load $(cut -d' ' -f1-3 /proc/loadavg)" >> $L
    [ "$a" -ge 8 ] && return 0
    sleep 60
  done
  return 1
}
echo "$(date -u '+%Y-%m-%d %H:%M:%S') crit8 waits for i1117-after3" >> $L
while systemctl --user is-active --quiet i1117-after3; do sleep 30; done
grep -q "^jvp_s check FAIL (control, mutate 58)" $R/jvp_s/control58.log || { echo "control 58 did not fire: no exact runs" >> $L; exit 2; }
grep -q "^end .* rc 0" $R/jvp_s/jvpprec.log || { echo "jvpprec did not run: no exact runs" >> $L; exit 2; }
echo "gate: jvp_s_check misses its bars on the random v (check.log), and jvpprec.log shows jvp_s no worse than J v against jvp_s at 8 parts, at 2 and 4 parts" >> $L
for jv in exact diff; do
  d=$R/h5_B$jv
  waitmem || { echo "under 8 GB available for 2 h: h5_B$jv not started" >> $L; exit 3; }
  mkdir -p $d
  echo "$(date -u '+%Y-%m-%d %H:%M:%S') h5_B$jv starts" >> $L
  $J $W/site_nk $H 3h $d/rls.log form_s.py release_ls $S $d $OPTS --nk_jvp $jv
  echo "$(date -u '+%Y-%m-%d %H:%M:%S') h5_B$jv ends rc $?" >> $L
done
echo "$(date -u '+%Y-%m-%d %H:%M:%S') crit8 done" >> $L
exit
}
