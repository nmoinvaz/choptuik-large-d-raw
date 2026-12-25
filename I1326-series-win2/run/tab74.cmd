@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py table D:\choptuik-1326ser\solver\inner_conv\data\conv_weak2_D74.csv D:\choptuik-1326ser-out\states\table74 >> D:\choptuik-1326ser-out\logs\tab74.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py table D:\choptuik-1326ser\solver\inner_conv\data\conv_weak2_D74.csv D:\choptuik-1326ser-out\states\table74 >> D:\choptuik-1326ser-out\logs\tab74.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\tab74.log
echo done > D:\choptuik-1326ser-out\run\tab74.exit
