@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_v.py go D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\states5c\s5_Dinf_M25_J120.npz 25:120:0.04:inf --out=D:\choptuik-1326ser-out\states\repro_s5 --show=1 >> D:\choptuik-1326ser-out\logs\repro5.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\states5c\s5_Dinf_M25_J120.npz 25:120:0.04:inf --out=D:\choptuik-1326ser-out\states\repro_s5 --show=1 >> D:\choptuik-1326ser-out\logs\repro5.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\repro5.log
echo ### conv_v.py go D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\states5\s5_D46_M25_J140.npz 25:140:0.04:46 --out=D:\choptuik-1326ser-out\states\repro_s5 --show=1 >> D:\choptuik-1326ser-out\logs\repro5.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\states5\s5_D46_M25_J140.npz 25:140:0.04:46 --out=D:\choptuik-1326ser-out\states\repro_s5 --show=1 >> D:\choptuik-1326ser-out\logs\repro5.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\repro5.log
echo done > D:\choptuik-1326ser-out\run\repro5.exit
