@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\bl74_6.npz 17:130,21:130 --it=20 --out=D:\choptuik-1326ser-out\states\i6_D74 >> D:\choptuik-1326ser-out\logs\i67.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\bl74_6.npz 17:130,21:130 --it=20 --out=D:\choptuik-1326ser-out\states\i6_D74 >> D:\choptuik-1326ser-out\logs\i67.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\i67.log
echo ### D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\walk7\D74.npz 21:130 --it=20 --out=D:\choptuik-1326ser-out\states\i7_D74 >> D:\choptuik-1326ser-out\logs\i67.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\walk7\D74.npz 21:130 --it=20 --out=D:\choptuik-1326ser-out\states\i7_D74 >> D:\choptuik-1326ser-out\logs\i67.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\i67.log
echo done > D:\choptuik-1326ser-out\run\i67.exit
