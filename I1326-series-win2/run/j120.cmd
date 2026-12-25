@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\j030_D66_17_130.npz 17:120,17:125 --it=15 --out=D:\choptuik-1326ser-out\states\j120_D66 >> D:\choptuik-1326ser-out\logs\j120.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\j030_D66_17_130.npz 17:120,17:125 --it=15 --out=D:\choptuik-1326ser-out\states\j120_D66 >> D:\choptuik-1326ser-out\logs\j120.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\j120.log
echo done > D:\choptuik-1326ser-out\run\j120.exit
