@echo off
set OPENBLAS_NUM_THREADS=5
set OMP_NUM_THREADS=5
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\ls.py D:\choptuik-1326ser-out\states\ls8_21_mid.npz --delta=0.5 --it=60 --out=D:\choptuik-1326ser-out\states\ls8_21 >> D:\choptuik-1326ser-out\logs\ls21c.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\ls.py D:\choptuik-1326ser-out\states\ls8_21_mid.npz --delta=0.5 --it=60 --out=D:\choptuik-1326ser-out\states\ls8_21 >> D:\choptuik-1326ser-out\logs\ls21c.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ls21c.log
echo done > D:\choptuik-1326ser-out\run\ls21c.exit
