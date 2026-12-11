#!/bin/sh
while ps -eo cmd | grep -q "[t]rack_run.py"; do sleep 5; done
echo track finished
