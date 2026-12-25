@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 17:80,21:100 --a=0.045 --L=2 --base=D:\choptuik-1326ser-out\states\blend6.npz --go=1 --show=1 --out=D:\choptuik-1326ser-out\states\s6b46.npz >> D:\choptuik-1326ser-out\logs\b7a.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 17:80,21:100 --a=0.045 --L=2 --base=D:\choptuik-1326ser-out\states\blend6.npz --go=1 --show=1 --out=D:\choptuik-1326ser-out\states\s6b46.npz >> D:\choptuik-1326ser-out\logs\b7a.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\b7a.log
echo done > D:\choptuik-1326ser-out\run\b7a.exit
