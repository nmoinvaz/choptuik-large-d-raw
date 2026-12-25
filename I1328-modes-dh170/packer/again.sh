set -e
cd ~/Source/out-rtC/packer
python3 pack.py ~/Source/out-rtC ~/Source/rtc-pack/I1328-modes-dh170 dh170
bash push.sh I1328-modes-dh170 2 "add the runs with the finer plan and the redone signs"
