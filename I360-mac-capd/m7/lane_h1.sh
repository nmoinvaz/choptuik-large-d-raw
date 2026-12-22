wait-arriba proc --full 'capd_flow_frame 5 c0 .*row17_arc'
cd /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/sa/360/m7; S="--num=mp --prec=128 --order=24 --tol=1e-20 --kv=0.125 --kc=128"; E="nice -n 10 /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/sa/360/m5/capd_flow_frame 7 c0"
$E ../m7_in/start20_frame.txt ../m7_in/leg21.txt $S --save=sets/h1 > h1_leg21.log 2>&1; echo "leg rc $?"
$E sets/h1_ray21.set ../resave/p21.txt $S --save=sets/h1again > h1_again.log 2>&1
diff <(grep -v '^#' sets/h1_ray21.set) <(grep -v '^#' sets/h1again_arc21_0.set) > /dev/null; echo "saved, loaded and saved again: diff exit $?"
$E sets/h1_ray21.set ../m7_in/row21_head2.txt $S > h1_row21.log 2>&1; echo "row rc $?"
