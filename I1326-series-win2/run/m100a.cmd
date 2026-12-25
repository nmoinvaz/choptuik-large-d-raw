@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_v.py go D:\choptuik-1326ser-out\states\c5_17_80_46.npz 21:100:0.045:46 --out=D:\choptuik-1326ser-out\states\c5 >> D:\choptuik-1326ser-out\logs\m100a.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\c5_17_80_46.npz 21:100:0.045:46 --out=D:\choptuik-1326ser-out\states\c5 >> D:\choptuik-1326ser-out\logs\m100a.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\m100a.log
echo ### conv_v.py go D:\choptuik-1326ser-out\states\c4_17_80_46.npz 21:100:0.045:46 --out=D:\choptuik-1326ser-out\states\c4 >> D:\choptuik-1326ser-out\logs\m100a.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\c4_17_80_46.npz 21:100:0.045:46 --out=D:\choptuik-1326ser-out\states\c4 >> D:\choptuik-1326ser-out\logs\m100a.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\m100a.log
echo ### D:\choptuik-1326ser-out\scripts\multi.py 6 45 21:100 --ref=21_100 --laws=1/(n+2),sqrt,n >> D:\choptuik-1326ser-out\logs\m100a.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\multi.py 6 45 21:100 --ref=21_100 --laws=1/(n+2),sqrt,n >> D:\choptuik-1326ser-out\logs\m100a.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\m100a.log
echo done > D:\choptuik-1326ser-out\run\m100a.exit
