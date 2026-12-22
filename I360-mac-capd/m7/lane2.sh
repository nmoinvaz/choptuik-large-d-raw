B=/Users/nathan/Source/choptuik-sa-i360/solver/proof/capd_flow/build/capd_flow; I=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/sa/360/m7_in; D=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/sa/360/m7; export CAPD_FLOW_PROGRESS=2
A="--prec=128 --order=24 --tol=1e-20"
nice -n 10 $B 7 c0 $I/start0.txt $I/leg1.txt $A --save=$D/sets/ray > $D/ray1_mp.log 2> $D/ray1_mp.err; echo "ray1 rc $?"
nice -n 10 $B 7 c0 $I/start0.txt $I/row00_head.txt $A > $D/row00_head_mp.log 2> $D/row00_head_mp.err; echo "row 0 rc $?"
