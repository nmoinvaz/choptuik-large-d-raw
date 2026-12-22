# one process: the M = 3 test of the driver's box part, then the M = 7 scout in parts of under 20 CPU minutes
wait-arriba pid 2496
cd /Users/nathan/Source/choptuik-sa-i360/solver/proof/capd_flow
/Users/nathan/venv-314/bin/python run_full.py run /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/sa/360/drive/m3_cover /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/sa/360/m3_box/box_M3.json /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/sa/360/m3_box /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/sa/360/drive/m3 --parts=controls,box --point=num=double,order=20,tol=1e-17 --c1=num=double,order=20,tol=1e-17 > /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/sa/360/drive/m3.log 2>&1
echo "m3 rc $?"
cd /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/sa/360/m7_scout
export CAPD_FLOW_PROGRESS=10
nice -n 10 ./capd_flow 7 c1 c1.txt ../m7_box/path.txt --num=double --order=20 --tol=1e-17 --kv=0.125 --kc=128 --cpu=1100 --save=set > part1.log 2> part1.err
echo "scout rc $?"; grep -E "STOP|DONE|FAIL" part1.log | cut -c1-150
