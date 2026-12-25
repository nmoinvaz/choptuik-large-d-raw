@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\fs6_D46_M17.npz 17:100,21:100 --out=D:\choptuik-1326ser-out\states\pf6 >> D:\choptuik-1326ser-out\logs\pf6.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\fs6_D46_M17.npz 17:100,21:100 --out=D:\choptuik-1326ser-out\states\pf6 >> D:\choptuik-1326ser-out\logs\pf6.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\pf6.log
echo done > D:\choptuik-1326ser-out\run\pf6.exit
