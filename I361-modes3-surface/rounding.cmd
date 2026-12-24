@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
C:\Users\nathan\Source\venv-i1326u\Scripts\python.exe -I -B -u C:\Users\nathan\Source\out-361ms2\rounding.py > C:\Users\nathan\Source\out-361ms2\rounding.log 2>&1
echo exit %errorlevel%>> C:\Users\nathan\Source\out-361ms2\rounding.log
C:\Users\nathan\Source\venv-i1326u\Scripts\python.exe -I -B -u C:\Users\nathan\Source\out-361ms2\rounding.py --mutate=unscaled > C:\Users\nathan\Source\out-361ms2\rounding_mut.log 2>&1
echo exit %errorlevel%>> C:\Users\nathan\Source\out-361ms2\rounding_mut.log
