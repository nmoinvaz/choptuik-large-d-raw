#!/bin/bash
{
date -u '+%F %T start'
nice -n 10 ./final_asm.sh /Users/nathan/Source/multidouble-inline-mbase MBASE2 && nice -n 10 ./final_asm.sh /Users/nathan/Source/multidouble-inline-main FMAIN2
echo "exit $?"; date -u '+%F %T end'
} > main2.log 2>&1
exit
