{
cd $HOME/Source/i1122
out=raw/I1122-dh370/far/lanecount.txt
: > $out
for V in AJ GJ; do
  f=$(ls site_$V/hpkernel/*.so | head -1)
  nice -n 10 objdump -d --no-show-raw-insn -C $f > /tmp/i1122_$V.dis 2>/dev/null
  echo "$V $(date -u +%T) insts $(grep -cP "^\s+[0-9a-f]+:\t" /tmp/i1122_$V.dis) calls $(grep -cP "\tcall" /tmp/i1122_$V.dis) calls_core_arch $(grep -P "\tcall" /tmp/i1122_$V.dis | grep -c "core::core_arch") bytes $(stat -c %s $f)" >> $out
done
echo done >> $out
exit
}
