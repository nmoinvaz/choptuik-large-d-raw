@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_walk.py D:\choptuik-1326ser-out\states\j030_D66_17_130.npz D:\choptuik-1326ser-out\states\walk7 --stops=68,70,74 --first=0.1 >> D:\choptuik-1326ser-out\logs\w7.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_walk.py D:\choptuik-1326ser-out\states\j030_D66_17_130.npz D:\choptuik-1326ser-out\states\walk7 --stops=68,70,74 --first=0.1 >> D:\choptuik-1326ser-out\logs\w7.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\w7.log
echo done > D:\choptuik-1326ser-out\run\w7.exit
