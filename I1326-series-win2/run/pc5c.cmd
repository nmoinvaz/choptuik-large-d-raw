@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\c5_from234.json 5_sqrt 7:30,9:40,11:50,13:60,15:70,17:80 --a=0.04 --go=1 --out=D:\choptuik-1326ser-out\states\pc5_234.npz >> D:\choptuik-1326ser-out\logs\pc5c.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\c5_from234.json 5_sqrt 7:30,9:40,11:50,13:60,15:70,17:80 --a=0.04 --go=1 --out=D:\choptuik-1326ser-out\states\pc5_234.npz >> D:\choptuik-1326ser-out\logs\pc5c.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\pc5c.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\c5_from1234.json 5_1/(n+2) 7:30,9:40,11:50,13:60,15:70,17:80 --a=0.04 --go=1 --out=D:\choptuik-1326ser-out\states\pc5_n2.npz >> D:\choptuik-1326ser-out\logs\pc5c.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\c5_from1234.json 5_1/(n+2) 7:30,9:40,11:50,13:60,15:70,17:80 --a=0.04 --go=1 --out=D:\choptuik-1326ser-out\states\pc5_n2.npz >> D:\choptuik-1326ser-out\logs\pc5c.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\pc5c.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\c5_from1234.json 5_sqrt 7:30,9:40,11:50,13:60,15:70,17:80 --a=0.045 --go=1 --out=D:\choptuik-1326ser-out\states\pc5_a45.npz >> D:\choptuik-1326ser-out\logs\pc5c.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\c5_from1234.json 5_sqrt 7:30,9:40,11:50,13:60,15:70,17:80 --a=0.045 --go=1 --out=D:\choptuik-1326ser-out\states\pc5_a45.npz >> D:\choptuik-1326ser-out\logs\pc5c.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\pc5c.log
echo done > D:\choptuik-1326ser-out\run\pc5c.exit
