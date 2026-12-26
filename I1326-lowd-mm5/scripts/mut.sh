cd ~/Source/out-lowd; export PATH=/opt/homebrew/bin:$PATH; L=mut.log; date -u +%T > $L
for m in product elimination equation sum; do nice -n 8 ~/Source/venv-1326t/bin/python check_ladder_dd.py s3_16.txt 16 --threads=2 --mutate=$m > mut_$m.txt 2>&1; echo "mutate $m rc $?; $(tail -2 mut_$m.txt | tr '\n' ' ')" >> $L; done; echo END >> $L
