@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_v.py go D:\choptuik-1326ser-out\states\ref1_17_80_46.npz 17:80:0.045:46 --out=D:\choptuik-1326ser-out\states\c1 --show=1 >> D:\choptuik-1326ser-out\logs\ref45.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\ref1_17_80_46.npz 17:80:0.045:46 --out=D:\choptuik-1326ser-out\states\c1 --show=1 >> D:\choptuik-1326ser-out\logs\ref45.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ref45.log
echo ### conv_v.py go D:\choptuik-1326ser-out\states\ref2_17_80_46.npz 17:80:0.045:46 --out=D:\choptuik-1326ser-out\states\c2 --show=1 >> D:\choptuik-1326ser-out\logs\ref45.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\ref2_17_80_46.npz 17:80:0.045:46 --out=D:\choptuik-1326ser-out\states\c2 --show=1 >> D:\choptuik-1326ser-out\logs\ref45.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ref45.log
echo ### conv_v.py go D:\choptuik-1326ser-out\states\ref3_17_80_46.npz 17:80:0.045:46 --out=D:\choptuik-1326ser-out\states\c3 --show=1 >> D:\choptuik-1326ser-out\logs\ref45.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\ref3_17_80_46.npz 17:80:0.045:46 --out=D:\choptuik-1326ser-out\states\c3 --show=1 >> D:\choptuik-1326ser-out\logs\ref45.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ref45.log
echo ### conv_v.py go D:\choptuik-1326ser-out\states\ref4_17_80_46.npz 17:80:0.045:46 --out=D:\choptuik-1326ser-out\states\c4 --show=1 >> D:\choptuik-1326ser-out\logs\ref45.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\ref4_17_80_46.npz 17:80:0.045:46 --out=D:\choptuik-1326ser-out\states\c4 --show=1 >> D:\choptuik-1326ser-out\logs\ref45.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ref45.log
echo ### conv_v.py go D:\choptuik-1326ser-out\states\ref5_17_80_46.npz 17:80:0.045:46 --out=D:\choptuik-1326ser-out\states\c5 --show=1 >> D:\choptuik-1326ser-out\logs\ref45.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\ref5_17_80_46.npz 17:80:0.045:46 --out=D:\choptuik-1326ser-out\states\c5 --show=1 >> D:\choptuik-1326ser-out\logs\ref45.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ref45.log
echo done > D:\choptuik-1326ser-out\run\ref45.exit
