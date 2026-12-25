@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\ls8b_D74.npz --a=0.035 --out=D:\choptuik-1326ser-out\states\a035.npz >> D:\choptuik-1326ser-out\logs\c35.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\ls8b_D74.npz --a=0.035 --out=D:\choptuik-1326ser-out\states\a035.npz >> D:\choptuik-1326ser-out\logs\c35.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\c35.log
echo done > D:\choptuik-1326ser-out\run\c35.exit
