@echo off
set OPENBLAS_NUM_THREADS=3
set OMP_NUM_THREADS=3
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\ls.py D:\choptuik-1326ser-out\states\fold_start_17_130.npz --out=D:\choptuik-1326ser-out\states\ls8_D74.npz >> D:\choptuik-1326ser-out\logs\ls8.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\ls.py D:\choptuik-1326ser-out\states\fold_start_17_130.npz --out=D:\choptuik-1326ser-out\states\ls8_D74.npz >> D:\choptuik-1326ser-out\logs\ls8.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ls8.log
echo done > D:\choptuik-1326ser-out\run\ls8.exit
