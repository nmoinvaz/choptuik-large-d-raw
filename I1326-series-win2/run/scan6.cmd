@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 9:40,11:50,13:60,15:70,17:80 --a=0.035 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D46_a0.035.npz >> D:\choptuik-1326ser-out\logs\scan6.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 9:40,11:50,13:60,15:70,17:80 --a=0.035 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D46_a0.035.npz >> D:\choptuik-1326ser-out\logs\scan6.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\scan6.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D63 9:40,11:50,13:60,15:70,17:80 --a=0.035 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D63_a0.035.npz >> D:\choptuik-1326ser-out\logs\scan6.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D63 9:40,11:50,13:60,15:70,17:80 --a=0.035 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D63_a0.035.npz >> D:\choptuik-1326ser-out\logs\scan6.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\scan6.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 9:40,11:50,13:60,15:70,17:80 --a=0.04 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D46_a0.04.npz >> D:\choptuik-1326ser-out\logs\scan6.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 9:40,11:50,13:60,15:70,17:80 --a=0.04 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D46_a0.04.npz >> D:\choptuik-1326ser-out\logs\scan6.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\scan6.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D63 9:40,11:50,13:60,15:70,17:80 --a=0.04 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D63_a0.04.npz >> D:\choptuik-1326ser-out\logs\scan6.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D63 9:40,11:50,13:60,15:70,17:80 --a=0.04 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D63_a0.04.npz >> D:\choptuik-1326ser-out\logs\scan6.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\scan6.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 9:40,11:50,13:60,15:70,17:80 --a=0.045 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D46_a0.045.npz >> D:\choptuik-1326ser-out\logs\scan6.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 9:40,11:50,13:60,15:70,17:80 --a=0.045 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D46_a0.045.npz >> D:\choptuik-1326ser-out\logs\scan6.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\scan6.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D63 9:40,11:50,13:60,15:70,17:80 --a=0.045 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D63_a0.045.npz >> D:\choptuik-1326ser-out\logs\scan6.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D63 9:40,11:50,13:60,15:70,17:80 --a=0.045 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D63_a0.045.npz >> D:\choptuik-1326ser-out\logs\scan6.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\scan6.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 9:40,11:50,13:60,15:70,17:80 --a=0.05 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D46_a0.05.npz >> D:\choptuik-1326ser-out\logs\scan6.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 9:40,11:50,13:60,15:70,17:80 --a=0.05 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D46_a0.05.npz >> D:\choptuik-1326ser-out\logs\scan6.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\scan6.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D63 9:40,11:50,13:60,15:70,17:80 --a=0.05 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D63_a0.05.npz >> D:\choptuik-1326ser-out\logs\scan6.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D63 9:40,11:50,13:60,15:70,17:80 --a=0.05 --L=2 --go=1 --out=D:\choptuik-1326ser-out\states\scan_6_D63_a0.05.npz >> D:\choptuik-1326ser-out\logs\scan6.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\scan6.log
echo done > D:\choptuik-1326ser-out\run\scan6.exit
