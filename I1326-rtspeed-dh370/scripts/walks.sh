# walks with and without the last point's factors: walks.sh M NODES STEP TO
cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
N="nice -n 10 new/shoot/target/quick/rtshoot"; M=$1; mkdir -p out/w
for d in 3.0475 3.05; do
  if [ ! -f out/w/s${M}_$d.rts ]; then
    if [ -n "$2" ]; then
      $N newton states/rt1_D${d}_M64.rts out/w/t${M}_$d.rts > /dev/null
      $N regrid out/w/t${M}_$d.rts out/w/r${M}_$d.rts --M=$M --nodes=$2
      $N newton out/w/r${M}_$d.rts out/w/s${M}_$d.rts
    else
      $N newton states/rt1_D${d}_M${M}.rts out/w/s${M}_$d.rts
    fi
  fi
done
for r in 1 0; do
  o=out/w/M${M}_h$3_r$r
  echo "== M $M step $3 reuse $r $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"
  /usr/bin/time -f "%e s wall, %U s user, %M kB, rc %x" $N walk $o out/w/s${M}_3.0475.rts out/w/s${M}_3.05.rts --to=$4 --step=$3 --max_step=$3 --min_step=0.000625 --theta=0.5 --top=1 --reuse=$r
done
