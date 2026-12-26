@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
set PYTHONUTF8=1
"C:\Users\nathan\Source\venv-i1326u\Scripts\python.exe" -B -u C:\Users\nathan\Source\out-1326s89\finish9.py J >> C:\Users\nathan\Source\out-1326s89\fin9J.log 2>&1
echo exit %errorlevel% >> C:\Users\nathan\Source\out-1326s89\fin9J.log
