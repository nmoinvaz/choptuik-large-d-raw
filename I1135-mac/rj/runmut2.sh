#!/bin/bash
{
nice -n 10 /Users/nathan/venv-314/bin/python rj_check.py --mutate=j3 > mut_j3.log 2>&1
echo "exit $?" >> mut_j3.log
nice -n 10 /Users/nathan/venv-314/bin/python rj_check.py > check.log 2>&1
echo "exit $?" >> check.log
echo done > mut2.done
exit
}
