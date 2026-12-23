@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
cd /d C:\Users\nathan\Source\choptuik-1326c\hp
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u second_low.py precision C:/Users/nathan/Source/out-1326c/states/formA_D55.npz --kf=13 --pts=1.579,1.75 --ulp --prec=320 --out=C:/Users/nathan/Source/out-1326c/data/prec/prec_D55_ulp.json > C:/Users/nathan/Source/out-1326c/logs/prec_D55_ulp.log 2>&1
echo exit %errorlevel% >> C:/Users/nathan/Source/out-1326c/logs/prec_D55_ulp.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u second_low.py precision C:/Users/nathan/Source/out-1326c/states/formA_D55.npz --kf=13 --pts=1.579,1.75 --ulp --mutate=double --prec=320 > C:/Users/nathan/Source/out-1326c/logs/prec_D55_mutdouble.log 2>&1
echo exit %errorlevel% >> C:/Users/nathan/Source/out-1326c/logs/prec_D55_mutdouble.log
