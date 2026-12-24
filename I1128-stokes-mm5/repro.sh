#!/bin/sh
# every command of section 18 from the committed script, into repro/; exit codes in repro.summary
cd /Users/nathan/Source/out-1128d || exit 9
R=/Users/nathan/Source/out-1128d/repro
J=--json=$R
B=--blocks=/Users/nathan/Source/out-1128s/s
mkdir -p "$R"
: > repro.summary
one() {
  name=$1
  cap=$2
  shift 2
  ./run.sh "repro_$name" "$cap" stokes_mp.py "$@"
  echo "$name $(tail -1 "repro_$name.stdout") :: $*" >> repro.summary
}
(one rows 40m rows 3 5 --csv $J) &
a=$!
(one second 60m rows 3 5 --at=second $J) &
b=$!
(one mut_coupling 30m rows 3 --mutate=coupling; one mut_second 20m rows 3 --mutate=second) &
c=$!
wait $a
one double 10m double $J
one double_mut 10m double $J --mutate=second
for M in 3 5; do
  one real$M 8m compare $M $B $J
  one planted$M 8m compare $M $B $J --planted
  one planted${M}_s1 8m compare $M $B $J --planted --second=1
  one planted${M}_left1 8m compare $M $B $J --planted --left=1 --second=1
  one planted${M}_lambda 8m compare $M $B $J --planted --mutate=lambda
  one real${M}_lambda 8m compare $M $B $J --mutate=lambda
done
wait $b $c
for M in 3 5; do
  one real${M}_second 8m compare $M $B $J --mutate=second
  one planted${M}_second 8m compare $M $B $J --planted --mutate=second
done
echo "done=$(date -u '+%H:%M:%S')" >> repro.summary
