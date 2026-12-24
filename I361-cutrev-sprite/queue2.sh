#!/bin/bash
cd ~/out361cutrev
G="--goal=1e-30 --dN=70"
( M2=25 TAG=_beyond25 ./runcut.sh 11 11 $G --mutate=beyond; M2=11 TAG=_beyond11 ./runcut.sh 11 11 $G --mutate=beyond ) &
( TAG=_shift ./runcut.sh 7 7 $G --mutate=shift; TAG=_inverse ./runcut.sh 7 7 $G --mutate=inverse; M2=17 TAG=_m17 ./runcut.sh 7 7 $G ) &
wait
