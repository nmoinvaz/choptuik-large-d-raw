B=/Users/nathan/Source/choptuik-sa-i360/solver/proof/capd_flow/build/capd_flow; I=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/sa/360/m7_in; D=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/sa/360/m7
for m in sign eps:2.000001; do
  nice -n 10 $B 7 c0 $I/start21.txt $I/row21_head.txt --num=double --order=20 --tol=1e-17 --mutate=$m > $D/row21_mut_${m%%:*}.log; echo "mutation $m rc $?"
done
