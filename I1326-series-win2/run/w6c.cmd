@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_walk.py D:\choptuik-1326ser-out\states\walk6\D74.npz D:\choptuik-1326ser-out\states\walk6b --J=80 --stops=100,250,1291 --first=0.25 >> D:\choptuik-1326ser-out\logs\w6c.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_walk.py D:\choptuik-1326ser-out\states\walk6\D74.npz D:\choptuik-1326ser-out\states\walk6b --J=80 --stops=100,250,1291 --first=0.25 >> D:\choptuik-1326ser-out\logs\w6c.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\w6c.log
echo done > D:\choptuik-1326ser-out\run\w6c.exit
