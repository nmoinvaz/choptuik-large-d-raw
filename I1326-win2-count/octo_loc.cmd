@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
set PYTHONUNBUFFERED=1
cd /d C:\Users\nathan\Source\choptuik-1326c\hp
C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe -u second_low.py locate C:/Users/nathan/Source/out-1326c/states/formA_D65.npz --kf=13 --octo=320 --circles=2.2309981,0.8240815,0.08 --procs=6 --data=C:/Users/nathan/Source/out-1326c/data/oc65 --tag=oc65 --allow_unraw > C:/Users/nathan/Source/out-1326c/logs/oc65.log 2>&1
echo exit %errorlevel% >> C:/Users/nathan/Source/out-1326c/logs/oc65.log
C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe -u second_low.py locate C:/Users/nathan/Source/out-1326c/states/formA_D55.npz --kf=13 --octo=320 --circles=2.2368485,0.7636914,0.08 --procs=6 --data=C:/Users/nathan/Source/out-1326c/data/oc55 --tag=oc55 --allow_unraw > C:/Users/nathan/Source/out-1326c/logs/oc55.log 2>&1
echo exit %errorlevel% >> C:/Users/nathan/Source/out-1326c/logs/oc55.log
