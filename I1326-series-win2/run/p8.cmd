@echo off
set OPENBLAS_NUM_THREADS=4
set OMP_NUM_THREADS=4
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\lf8_17_130.npz 17:130,21:130,25:130 --it=30 --out=D:\choptuik-1326ser-out\states\p8_D74 >> D:\choptuik-1326ser-out\logs\p8.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\lf8_17_130.npz 17:130,21:130,25:130 --it=30 --out=D:\choptuik-1326ser-out\states\p8_D74 >> D:\choptuik-1326ser-out\logs\p8.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\p8.log
echo done > D:\choptuik-1326ser-out\run\p8.exit
