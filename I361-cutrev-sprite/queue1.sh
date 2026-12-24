#!/bin/bash
cd ~/out361cutrev
for M in 3 5 7 9; do TAG=_t ./runcut.sh $M $M --goal=1e-30 --dN=70; done
for M in 11 13; do while [ ! -f in/START_M$M.npz ]; do sleep 10; done; TAG=_t ./runcut.sh $M $M --goal=1e-30 --dN=70; done
