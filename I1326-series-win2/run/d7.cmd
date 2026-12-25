@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\defl.py 17:80 3456 --n=7 --a=0.034 --show=1 --rounds=5 >> D:\choptuik-1326ser-out\logs\d7.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\defl.py 17:80 3456 --n=7 --a=0.034 --show=1 --rounds=5 >> D:\choptuik-1326ser-out\logs\d7.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\d7.log
echo ### D:\choptuik-1326ser-out\scripts\defl.py 17:80 456 --n=7 --a=0.034 --show=1 --rounds=5 >> D:\choptuik-1326ser-out\logs\d7.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\defl.py 17:80 456 --n=7 --a=0.034 --show=1 --rounds=5 >> D:\choptuik-1326ser-out\logs\d7.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\d7.log
echo done > D:\choptuik-1326ser-out\run\d7.exit
