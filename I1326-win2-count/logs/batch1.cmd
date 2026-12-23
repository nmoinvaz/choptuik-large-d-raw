@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
set RAYON_NUM_THREADS=1
set PYTHONUNBUFFERED=1
cd /d C:\Users\nathan\Source\choptuik-1326c\hp
"C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe" -u second_low.py count C:\Users\nathan\Source\out-1326c\states\formA_D65.npz --kf=13 --h0=0.4 --lam=1.964641632798 --fmax=1e-20 --procs=7 --data=C:\Users\nathan\Source\out-1326c\data\s65 --tag=s65_kf13 --allow_unraw > C:\Users\nathan\Source\out-1326c\logs\s65_kf13.log 2>&1
echo exit %errorlevel% >> C:\Users\nathan\Source\out-1326c\logs\s65_kf13.log
"C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe" -u second_low.py count C:\Users\nathan\Source\out-1326c\states\formA_D55.npz --kf=11 --h0=0.4 --lam=1.951264497029 --fmax=1e-20 --procs=7 --data=C:\Users\nathan\Source\out-1326c\data\s55k11 --tag=s55_kf11 --allow_unraw > C:\Users\nathan\Source\out-1326c\logs\s55_kf11.log 2>&1
echo exit %errorlevel% >> C:\Users\nathan\Source\out-1326c\logs\s55_kf11.log
"C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe" -u second_low.py count C:\Users\nathan\Source\out-1326c\states\formA_D55.npz --kf=15 --h0=0.4 --lam=1.951264497029 --fmax=1e-20 --procs=7 --data=C:\Users\nathan\Source\out-1326c\data\s55k15 --tag=s55_kf15 --allow_unraw > C:\Users\nathan\Source\out-1326c\logs\s55_kf15.log 2>&1
echo exit %errorlevel% >> C:\Users\nathan\Source\out-1326c\logs\s55_kf15.log
"C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe" -u second_low.py count C:\Users\nathan\Source\out-1326c\states\formA_D65.npz --kf=11 --h0=0.4 --lam=1.964641632798 --fmax=1e-20 --procs=7 --data=C:\Users\nathan\Source\out-1326c\data\s65k11 --tag=s65_kf11 --allow_unraw > C:\Users\nathan\Source\out-1326c\logs\s65_kf11.log 2>&1
echo exit %errorlevel% >> C:\Users\nathan\Source\out-1326c\logs\s65_kf11.log
"C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe" -u second_low.py count C:\Users\nathan\Source\out-1326c\states\formA_D65.npz --kf=15 --h0=0.4 --lam=1.964641632798 --fmax=1e-20 --procs=7 --data=C:\Users\nathan\Source\out-1326c\data\s65k15 --tag=s65_kf15 --allow_unraw > C:\Users\nathan\Source\out-1326c\logs\s65_kf15.log 2>&1
echo exit %errorlevel% >> C:\Users\nathan\Source\out-1326c\logs\s65_kf15.log
