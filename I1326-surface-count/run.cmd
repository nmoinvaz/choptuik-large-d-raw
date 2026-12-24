@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
"C:\Users\nathan\Source\venv-i1326u\Scripts\python.exe" -u "C:\Users\nathan\Source\out-1326hw\run.py" %1 >> "C:\Users\nathan\Source\out-1326hw\logs\driver_%1.log" 2>&1
exit /b %errorlevel%
