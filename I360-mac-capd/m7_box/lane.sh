set -u
B=/Users/nathan/Source/choptuik-sa-i360/solver/proof/capd_flow/build/capd_flow; D=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/sa/360/m7_box; export CAPD_FLOW_PROGRESS=5
nice -n 10 $B 7 c1 $D/c1.txt $D/leg1.txt --prec=128 --order=32 --tol=1e-28 --save=$D/leg1 > $D/leg1_c1.log 2> $D/leg1_c1.err
echo "c1 rc $?"
nice -n 10 $B 7 c0 $D/point.txt $D/leg1.txt --prec=160 --order=39 --tol=1e-34 --save=$D/leg1pt > $D/leg1_pt.log 2> $D/leg1_pt.err
echo "c0 rc $?"
nice -n 10 $B 7 c1 $D/c1.txt $D/path.txt --num=double --order=20 --tol=1e-17 --cpu=700 --save=$D/dbl > $D/dbl_c1.log 2> $D/dbl_c1.err
echo "double rc $?"
