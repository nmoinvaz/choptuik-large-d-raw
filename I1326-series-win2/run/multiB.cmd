@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\multi.py 6 345 17:60,21:60,21:80 >> D:\choptuik-1326ser-out\logs\multiB.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\multi.py 6 345 17:60,21:60,21:80 >> D:\choptuik-1326ser-out\logs\multiB.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\multiB.log
echo done > D:\choptuik-1326ser-out\run\multiB.exit
