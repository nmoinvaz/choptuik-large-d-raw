@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\i7_D74_21_130.npz 25:130 --it=20 --out=D:\choptuik-1326ser-out\states\i7_D74 >> D:\choptuik-1326ser-out\logs\m25.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\i7_D74_21_130.npz 25:130 --it=20 --out=D:\choptuik-1326ser-out\states\i7_D74 >> D:\choptuik-1326ser-out\logs\m25.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\m25.log
echo done > D:\choptuik-1326ser-out\run\m25.exit
