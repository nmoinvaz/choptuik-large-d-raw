B=/Users/nathan/Source/choptuik-sa-i360/solver/proof/capd_flow/build/capd_flow; D=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/sa/360/m3_box; export CAPD_FLOW_PROGRESS=5
A="--prec=128 --order=30 --tol=1e-28"
nice -n 10 $B 3 c1 $D/c1.txt $D/path.txt $A > $D/c1.log 2> $D/c1.err; echo "c1 rc $?"
nice -n 10 $B 3 c0 $D/point.txt $D/path.txt $A > $D/point.log 2> $D/point.err; echo "c0 rc $?"
