@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\i6_D74_21_130.npz --lift=25:130 --delta=0.5 --out=D:\choptuik-1326ser-out\states\i6_D74_25_130.npz >> D:\choptuik-1326ser-out\logs\six25.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\i6_D74_21_130.npz --lift=25:130 --delta=0.5 --out=D:\choptuik-1326ser-out\states\i6_D74_25_130.npz >> D:\choptuik-1326ser-out\logs\six25.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\six25.log
echo done > D:\choptuik-1326ser-out\run\six25.exit
