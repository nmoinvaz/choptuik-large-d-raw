@echo off
set OPENBLAS_NUM_THREADS=4
set OMP_NUM_THREADS=4
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\lsgrid.py D:\choptuik-1326ser-out\states\fold_start_17_130.npz --half=1.5,1.5 --n=7 --out=D:\choptuik-1326ser-out\states\g8 >> D:\choptuik-1326ser-out\logs\g8.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\lsgrid.py D:\choptuik-1326ser-out\states\fold_start_17_130.npz --half=1.5,1.5 --n=7 --out=D:\choptuik-1326ser-out\states\g8 >> D:\choptuik-1326ser-out\logs\g8.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\g8.log
echo done > D:\choptuik-1326ser-out\run\g8.exit
