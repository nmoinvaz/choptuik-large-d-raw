@echo off
set OPENBLAS_NUM_THREADS=4
set OMP_NUM_THREADS=4
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\i6_D74_17_130.npz --a=0.025 --out=D:\choptuik-1326ser-out\states\i6a.npz >> D:\choptuik-1326ser-out\logs\a67.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\i6_D74_17_130.npz --a=0.025 --out=D:\choptuik-1326ser-out\states\i6a.npz >> D:\choptuik-1326ser-out\logs\a67.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\a67.log
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\walk7\D74.npz --a=0.025 --out=D:\choptuik-1326ser-out\states\i7a.npz >> D:\choptuik-1326ser-out\logs\a67.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\walk7\D74.npz --a=0.025 --out=D:\choptuik-1326ser-out\states\i7a.npz >> D:\choptuik-1326ser-out\logs\a67.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\a67.log
echo done > D:\choptuik-1326ser-out\run\a67.exit
