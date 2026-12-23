@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
cd /d C:\Users\nathan\Source\choptuik-1326c\hp
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u second_low.py precision C:/Users/nathan/Source/out-1326c/states/formA_D80.npz --kf=13 --fmax=1e-18 --pts=1.4,0.0 --prec=320 --out=C:/Users/nathan/Source/out-1326c/data/prec/prec_D80_a.json > C:/Users/nathan/Source/out-1326c/logs/prec_D80_a.log 2>&1
echo exit %errorlevel% >> C:/Users/nathan/Source/out-1326c/logs/prec_D80_a.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u second_low.py precision C:/Users/nathan/Source/out-1326c/states/formA_D80.npz --kf=13 --fmax=1e-18 --pts=1.45,0.0 --prec=320 --out=C:/Users/nathan/Source/out-1326c/data/prec/prec_D80_b.json > C:/Users/nathan/Source/out-1326c/logs/prec_D80_b.log 2>&1
echo exit %errorlevel% >> C:/Users/nathan/Source/out-1326c/logs/prec_D80_b.log
