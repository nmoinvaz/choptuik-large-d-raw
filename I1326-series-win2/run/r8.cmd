@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\ls8b_D74.npz 17:130,21:130 --it=12 --out=D:\choptuik-1326ser-out\states\r8_D74 >> D:\choptuik-1326ser-out\logs\r8.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\ls8b_D74.npz 17:130,21:130 --it=12 --out=D:\choptuik-1326ser-out\states\r8_D74 >> D:\choptuik-1326ser-out\logs\r8.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\r8.log
echo done > D:\choptuik-1326ser-out\run\r8.exit
