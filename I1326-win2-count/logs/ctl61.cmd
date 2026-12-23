@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
set RAYON_NUM_THREADS=1
set PYTHONUNBUFFERED=1
cd /d C:\Users\nathan\Source\choptuik-1326c\hp
"C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe" -u second_low.py count C:\Users\nathan\Source\out-1326c\states\up23_D61.npz --M=32 --kf=13 --h0=0.4 --lam=2.043532530673195 --fmax=1e-20 --procs=7 --data=C:\Users\nathan\Source\out-1326c\data\ctl61 --tag=ctl61 --allow_unraw > "C:\Users\nathan\Source\out-1326c\logs\ctl61.log" 2>&1
echo exit %errorlevel% >> "C:\Users\nathan\Source\out-1326c\logs\ctl61.log"
