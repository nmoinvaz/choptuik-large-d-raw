@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 21:60,23:70 --a=0.04 --L=2 --go=1 --show=1 --out=D:\choptuik-1326ser-out\states\m21.npz >> D:\choptuik-1326ser-out\logs\m21.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 21:60,23:70 --a=0.04 --L=2 --go=1 --show=1 --out=D:\choptuik-1326ser-out\states\m21.npz >> D:\choptuik-1326ser-out\logs\m21.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\m21.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 25:60 --a=0.04 --L=2 --go=1 --show=1 --out=D:\choptuik-1326ser-out\states\m25.npz >> D:\choptuik-1326ser-out\logs\m21.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 25:60 --a=0.04 --L=2 --go=1 --show=1 --out=D:\choptuik-1326ser-out\states\m25.npz >> D:\choptuik-1326ser-out\logs\m21.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\m21.log
echo done > D:\choptuik-1326ser-out\run\m21.exit
