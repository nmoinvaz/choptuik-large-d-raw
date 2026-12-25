@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\plant.py 13:60 >> D:\choptuik-1326ser-out\logs\plant.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\plant.py 13:60 >> D:\choptuik-1326ser-out\logs\plant.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\plant.log
echo ### D:\choptuik-1326ser-out\scripts\plant.py 13:80 >> D:\choptuik-1326ser-out\logs\plant.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\plant.py 13:80 >> D:\choptuik-1326ser-out\logs\plant.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\plant.log
echo done > D:\choptuik-1326ser-out\run\plant.exit
