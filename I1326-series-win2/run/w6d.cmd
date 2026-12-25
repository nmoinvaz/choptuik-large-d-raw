@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_walk.py D:\choptuik-1326ser-out\states\bl66_6.npz D:\choptuik-1326ser-out\states\walk6c --stops=74,100,250,1291 --first=0.1 >> D:\choptuik-1326ser-out\logs\w6d.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_walk.py D:\choptuik-1326ser-out\states\bl66_6.npz D:\choptuik-1326ser-out\states\walk6c --stops=74,100,250,1291 --first=0.1 >> D:\choptuik-1326ser-out\logs\w6d.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\w6d.log
echo done > D:\choptuik-1326ser-out\run\w6d.exit
