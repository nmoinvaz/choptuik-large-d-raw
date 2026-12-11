#!/bin/zsh
# usage: job_author.sh NAME MODE   (MODE = enclose | selftest): the author's own mutation NAME (the code's --mutate), fixed file
source VENV/bin/activate
name="$1"; mode="$2"
out=SPRITE_OUT/mut/logs_author/${name}_${mode}
cd CHECKOUT
case "$mode" in
  enclose)  nice -n 10 python SPRITE_OUT/mut/enclose_mut_final.py enclose --center SPRITE_OUT/runs/orig_centre.json --box 1e-14 --rounds 2 --mutate $name > ${out}.log 2>&1 ;;
  selftest) nice -n 10 python SPRITE_OUT/mut/enclose_mut_final.py selftest --quick --mutate $name > ${out}.log 2>&1 ;;
esac
echo "exit $?" >> ${out}.log
