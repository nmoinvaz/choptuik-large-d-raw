# the final states of the four whole solves against each other; run in out-crates/rtgs/out on macmini-m5-pro
export PATH=/opt/homebrew/bin:$PATH
cd ~/Source/out-crates/rtgs/out || exit 1
date -u
shasum -a 256 ../in/3.01.rts new.rts old.rts product4.rts product8.rts
cmp new.rts old.rts && echo "old and new: the same bytes"
cmp product4.rts product8.rts && echo "4 and 8 threads: the same bytes"
echo "-- new against old"; python3 ../states.py new.rts old.rts
echo "-- new against product4"; python3 ../states.py new.rts product4.rts
echo "-- new against the start (must differ)"; python3 ../states.py new.rts ../in/pre_3.01.rts
for f in new product4; do echo "-- resid $f"; RAYON_NUM_THREADS=1 nice -n 10 ../target/release/rtshoot resid $f.rts --kc=256 --ks=240 2>/dev/null | tail -2; done
echo "all done"
