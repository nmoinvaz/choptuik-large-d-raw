@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
set RAYON_NUM_THREADS=1
set PYTHONUNBUFFERED=1
cd /d C:\Users\nathan\Source\choptuik-1326c\hp
"C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe" -u second_low.py count C:\Users\nathan\Source\out-1326c\states\formA_D55.npz --kf=13 --h0=0.4 --lam=1.951264497029 --fmax=1e-20 --procs=6 --data=C:\Users\nathan\Source\out-1326c\data\s55 --tag=s55_kf13 --allow_unraw > "C:\Users\nathan\Source\out-1326c\logs\s55_kf13.log" 2>&1
echo exit %errorlevel% >> "C:\Users\nathan\Source\out-1326c\logs\s55_kf13.log"
