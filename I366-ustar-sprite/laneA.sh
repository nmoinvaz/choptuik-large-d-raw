#!/bin/zsh
cd ~/out366x
for u in 0.0100 0.0105 0.0110 0.0120; do
  while [ ! -f ~/out366x/lab/labelflow_u$u.json ]; do sleep 5; done
  ./labrow.sh $u 0.142
done
