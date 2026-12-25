@echo off
set OPENBLAS_NUM_THREADS=6
set OMP_NUM_THREADS=6
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py table D:\choptuik-1326ser\solver\inner_conv\data\conv_weak2.csv D:\choptuik-1326ser-out\states\table >> D:\choptuik-1326ser-out\logs\ftab.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py table D:\choptuik-1326ser\solver\inner_conv\data\conv_weak2.csv D:\choptuik-1326ser-out\states\table >> D:\choptuik-1326ser-out\logs\ftab.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ftab.log
echo done > D:\choptuik-1326ser-out\run\ftab.exit
