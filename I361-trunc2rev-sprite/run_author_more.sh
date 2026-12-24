cd ~/w361trunc2rev/solver/inner_conv
for m in unweighted k0 noerr; do nice -n 10 ~/venv/bin/python -I trunc_norms2.py /home/sprite/in361/inf130.json /tmp/n2m.json --old=data/trunc_norms.json --mutate=$m > /tmp/am2.log 2>&1; echo "trunc_norms2.py --mutate=$m -> exit $?" >> /home/sprite/out361trunc2rev/author_mut2.txt; done
nice -n 10 ~/venv/bin/python -I trunc_check2.py --center=/home/sprite/in361/inf130.json > /home/sprite/out361trunc2rev/author_check2_center.log 2>&1; echo "trunc_check2.py --center -> exit $?" >> /home/sprite/out361trunc2rev/author_mut2.txt
nice -n 10 ~/venv/bin/python -I trunc_check2.py --center=/home/sprite/in361/inf130.json --mutate=tiny > /tmp/am3.log 2>&1; echo "trunc_check2.py --center --mutate=tiny -> exit $?" >> /home/sprite/out361trunc2rev/author_mut2.txt
