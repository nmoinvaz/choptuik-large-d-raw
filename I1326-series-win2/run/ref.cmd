@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_v.py go D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\states5\s5_D46_M21_J100.npz 17:80:0.04:46 --out=D:\choptuik-1326ser-out\states\ref5 --show=1 >> D:\choptuik-1326ser-out\logs\ref.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\states5\s5_D46_M21_J100.npz 17:80:0.04:46 --out=D:\choptuik-1326ser-out\states\ref5 --show=1 >> D:\choptuik-1326ser-out\logs\ref.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ref.log
echo ### conv_v.py go D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\states4\s4_D46_M17_J100.npz 17:80:0.05:46 --out=D:\choptuik-1326ser-out\states\ref4 --show=1 >> D:\choptuik-1326ser-out\logs\ref.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\states4\s4_D46_M17_J100.npz 17:80:0.05:46 --out=D:\choptuik-1326ser-out\states\ref4 --show=1 >> D:\choptuik-1326ser-out\logs\ref.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ref.log
echo ### conv_v.py go D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\states3\s3_D46_M17_J120.npz 17:80:0.05:46 --out=D:\choptuik-1326ser-out\states\ref3 --show=1 >> D:\choptuik-1326ser-out\logs\ref.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\states3\s3_D46_M17_J120.npz 17:80:0.05:46 --out=D:\choptuik-1326ser-out\states\ref3 --show=1 >> D:\choptuik-1326ser-out\logs\ref.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ref.log
echo ### conv_v.py go D:\choptuik-1326ser-out\states\s2_13_80_46.npz 17:80:0.06:46 --out=D:\choptuik-1326ser-out\states\ref2 --show=1 >> D:\choptuik-1326ser-out\logs\ref.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\s2_13_80_46.npz 17:80:0.06:46 --out=D:\choptuik-1326ser-out\states\ref2 --show=1 >> D:\choptuik-1326ser-out\logs\ref.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ref.log
echo ### conv_v.py go D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\conv_first_D46_M13_J100.npz 17:80:0.07:46 --out=D:\choptuik-1326ser-out\states\ref1 --show=1 >> D:\choptuik-1326ser-out\logs\ref.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\conv_first_D46_M13_J100.npz 17:80:0.07:46 --out=D:\choptuik-1326ser-out\states\ref1 --show=1 >> D:\choptuik-1326ser-out\logs\ref.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ref.log
echo done > D:\choptuik-1326ser-out\run\ref.exit
