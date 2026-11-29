#!/bin/bash
# #1117 on dh610 after build_nk.sh: criterion 6 (site_nk against site_z bit for bit, with its control), criterion 7
# (jvp_s_check.py and its control) and criterion 1's control, one after another on 2 threads
{
W=/home/nathan/Source/choptuik-large-d-1088a
J=/home/nathan/Source/choptuik-i1117/hp/nkjob2.sh
H=/home/nathan/Source/choptuik-i1117/hp
R=/home/nathan/Source/raw-i1117/I1117-dh610
S=$R/inputs/D1291_jump_s_D1291.0000.npz
B=$R/bits
mkdir -p $B $R/jvp_s
while systemctl --user is-active --quiet i1117-build4; do sleep 30; done
grep -q "^built" /home/nathan/Source/choptuik-i1117/build_nk.log || { echo "no build"; exit 2; }
$J $W/site_z $H 1h $B/dump_z.log form_s_nk.py dump $S $B/z.npz --harm 5 --threads 2
$J $W/site_nk $H 1h $B/dump_nk.log form_s_nk.py dump $S $B/nk.npz --harm 5 --threads 2
$J $W/site_z $H 1h $B/dump_z51.log form_s_nk.py dump $S $B/z_mut51.npz --harm 5 --threads 2 --what res8 --mutate 51
$J $W/site_z $H 10m $B/bitcmp.log form_s_nk.py bitcmp $B/nk.npz $B/z.npz --expect same
$J $W/site_z $H 10m $B/bitcmp.log form_s_nk.py bitcmp $B/z_mut51.npz $B/z.npz --expect differ
$J $W/site_nk $W/hp_nk 1h $R/jvp_s/check.log jvp_s_check.py $S --kfreeze 3 --threads 2
$J $W/site_nk $W/hp_nk 1h $R/jvp_s/control58.log jvp_s_check.py $S --kfreeze 3 --threads 2 --parts 4 --mutate 58
$J $W/site_z $H 1h $R/jvpcheck/control_delta.log form_s_nk.py jvpcheck $S $R/jvpcheck --harm 5 --threads 2 --hexp 210 \
  --mutate delta --jac_from $B/z.npz
echo "after_build done $(date -u +%H:%M:%S)"
exit
}
