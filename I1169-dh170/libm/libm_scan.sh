#!/bin/bash
# libm imports of a built hpkernel and the functions whose code calls them (Linux x86-64, glibc).
#   libm_scan.sh <path to _hpkernel*.so> <tag>      writes libm_got_<tag>.txt, libm_callers_<tag>.txt
# Every libm call of a Rust cdylib goes through the GOT slot of its R_X86_64_GLOB_DAT relocation; objdump prints the slot's
# address after '#' on each instruction that reads it.
set -e
so=$1; tag=$2
readelf -r --wide "$so" | grep -E "R_X86_64_(GLOB_DAT|JUMP_SLOT)" \
  | grep -E " (pow|powf|exp|exp2|exp10|expm1|log|log2|log10|log1p|sin|cos|tan|sincos|asin|acos|atan|atan2|sinh|cosh|tanh|hypot|cbrt|erf|erfc|tgamma|lgamma|fma|fmod|floor|ceil|round|trunc|rint|nearbyint|ldexp|frexp|scalbn|cabs)@" \
  | awk '{print $1, $5}' > libm_got_$tag.txt
pat=$(awk '{sub(/^0+/,"",$1); printf "%s%s", (NR>1?"|":""), $1}' libm_got_$tag.txt)
objdump -d --no-show-raw-insn -C "$so" | awk -v pat="# ($pat) " '/^[0-9a-f]+ <.*>:$/ {fn=$0} $0 ~ pat {print fn " :: " $0}' > libm_callers_$tag.txt
python3 -I libm_sum.py libm_callers_$tag.txt libm_got_$tag.txt
