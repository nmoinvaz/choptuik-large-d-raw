@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_v.py go D:\choptuik-1326ser-out\states\c3_17_80_46.npz 21:100:0.045:46 --out=D:\choptuik-1326ser-out\states\c3 >> D:\choptuik-1326ser-out\logs\m100b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\c3_17_80_46.npz 21:100:0.045:46 --out=D:\choptuik-1326ser-out\states\c3 >> D:\choptuik-1326ser-out\logs\m100b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\m100b.log
echo ### conv_v.py go D:\choptuik-1326ser-out\states\c2_17_80_46.npz 21:100:0.045:46 --out=D:\choptuik-1326ser-out\states\c2 >> D:\choptuik-1326ser-out\logs\m100b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\c2_17_80_46.npz 21:100:0.045:46 --out=D:\choptuik-1326ser-out\states\c2 >> D:\choptuik-1326ser-out\logs\m100b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\m100b.log
echo done > D:\choptuik-1326ser-out\run\m100b.exit
