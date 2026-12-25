@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_v.py go D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\seed2_D45.npz 13:80:0.06:46 --out=D:\choptuik-1326ser-out\states\s2 --show=1 >> D:\choptuik-1326ser-out\logs\s2d46.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\seed2_D45.npz 13:80:0.06:46 --out=D:\choptuik-1326ser-out\states\s2 --show=1 >> D:\choptuik-1326ser-out\logs\s2d46.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\s2d46.log
echo done > D:\choptuik-1326ser-out\run\s2d46.exit
