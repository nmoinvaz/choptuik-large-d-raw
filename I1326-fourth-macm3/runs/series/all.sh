for f in raw/I1326-fourth-macm3/s/*/*.npz; do
  run=$(basename $(dirname $f)); n=$(basename $f .npz)
  j=$(perl -e 'alarm 300; exec @ARGV' nice -n 12 /Users/nathan/Source/venv-1328s4/bin/python /Users/nathan/Source/choptuik-1328s4/hp/horizon_ks_check.py $f --kc=330 --kc2=420 --ks=500,650 --threads=5 2>/dev/null | grep '^{')
  echo "$run $n $j"
done
