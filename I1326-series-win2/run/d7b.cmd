@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\defl.py 17:100 3456 --n=7 --a=0.045 --show=1 --rounds=3 >> D:\choptuik-1326ser-out\logs\d7b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\defl.py 17:100 3456 --n=7 --a=0.045 --show=1 --rounds=3 >> D:\choptuik-1326ser-out\logs\d7b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\d7b.log
echo ### D:\choptuik-1326ser-out\scripts\defl.py 17:100 456 --n=7 --a=0.045 --show=1 --rounds=3 --law=1/(n+2) >> D:\choptuik-1326ser-out\logs\d7b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\defl.py 17:100 456 --n=7 --a=0.045 --show=1 --rounds=3 --law=1/(n+2) >> D:\choptuik-1326ser-out\logs\d7b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\d7b.log
echo ### D:\choptuik-1326ser-out\scripts\defl.py 17:100 56 --n=7 --a=0.045 --show=1 --rounds=3 >> D:\choptuik-1326ser-out\logs\d7b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\defl.py 17:100 56 --n=7 --a=0.045 --show=1 --rounds=3 >> D:\choptuik-1326ser-out\logs\d7b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\d7b.log
echo ### D:\choptuik-1326ser-out\scripts\defl.py 17:100 3456 --n=7 --a=0.045 --show=1 --rounds=3 --law=1/(n+2) >> D:\choptuik-1326ser-out\logs\d7b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\defl.py 17:100 3456 --n=7 --a=0.045 --show=1 --rounds=3 --law=1/(n+2) >> D:\choptuik-1326ser-out\logs\d7b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\d7b.log
echo done > D:\choptuik-1326ser-out\run\d7b.exit
