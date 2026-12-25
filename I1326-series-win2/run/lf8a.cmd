@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\lmfree.py D:\choptuik-1326ser-out\states\lr8_start_17_110.npz 17:130 --out=D:\choptuik-1326ser-out\states\lf8_17_130.npz >> D:\choptuik-1326ser-out\logs\lf8a.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\lmfree.py D:\choptuik-1326ser-out\states\lr8_start_17_110.npz 17:130 --out=D:\choptuik-1326ser-out\states\lf8_17_130.npz >> D:\choptuik-1326ser-out\logs\lf8a.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\lf8a.log
echo done > D:\choptuik-1326ser-out\run\lf8a.exit
