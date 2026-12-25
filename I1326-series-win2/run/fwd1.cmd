@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\fwd.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 9 60 0.025 30 >> D:\choptuik-1326ser-out\logs\fwd1.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\fwd.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 9 60 0.025 30 >> D:\choptuik-1326ser-out\logs\fwd1.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\fwd1.log
echo ### D:\choptuik-1326ser-out\scripts\fwd.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 9 60 0.035 30 >> D:\choptuik-1326ser-out\logs\fwd1.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\fwd.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 9 60 0.035 30 >> D:\choptuik-1326ser-out\logs\fwd1.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\fwd1.log
echo ### D:\choptuik-1326ser-out\scripts\fwd.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 11 60 0.025 30 >> D:\choptuik-1326ser-out\logs\fwd1.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\fwd.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 11 60 0.025 30 >> D:\choptuik-1326ser-out\logs\fwd1.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\fwd1.log
echo ### D:\choptuik-1326ser-out\scripts\fwd.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 11 60 0.035 30 >> D:\choptuik-1326ser-out\logs\fwd1.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\fwd.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 11 60 0.035 30 >> D:\choptuik-1326ser-out\logs\fwd1.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\fwd1.log
echo ### D:\choptuik-1326ser-out\scripts\fwd.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 13 60 0.025 30 >> D:\choptuik-1326ser-out\logs\fwd1.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\fwd.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 13 60 0.025 30 >> D:\choptuik-1326ser-out\logs\fwd1.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\fwd1.log
echo ### D:\choptuik-1326ser-out\scripts\fwd.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 13 60 0.035 30 >> D:\choptuik-1326ser-out\logs\fwd1.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\fwd.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 13 60 0.035 30 >> D:\choptuik-1326ser-out\logs\fwd1.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\fwd1.log
echo done > D:\choptuik-1326ser-out\run\fwd1.exit
