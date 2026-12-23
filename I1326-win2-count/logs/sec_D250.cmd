@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
set RAYON_NUM_THREADS=1
set PYTHONUNBUFFERED=1
cd /d C:\Users\nathan\Source\choptuik-1326c\hp
"C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe" -u second_low.py count C:\Users\nathan\Source\out-1326c\states\sec_D250_Br.npz --lam=1.9962594076 --fmax=1e-20 --octo=320 --boxes=B1a,B1b,B1c,B1 --aL=0.3 --aR=6.0 --h0=0.9 --tol=1.5 --procs=1 --data=C:\Users\nathan\Source\out-1326c\data\sec250 --tag=sec_D250 --allow_unraw > "C:\Users\nathan\Source\out-1326c\logs\sec_D250.log" 2>&1
echo exit %errorlevel% >> "C:\Users\nathan\Source\out-1326c\logs\sec_D250.log"
