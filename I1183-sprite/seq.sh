#!/bin/bash
# seq.sh TREE K...: chains of the given Ks in order, in one tree
T=$1; shift
for K in "$@"; do bash ~/out1183/chain.sh $T $K; done
