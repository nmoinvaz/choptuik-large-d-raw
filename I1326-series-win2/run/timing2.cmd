@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\timing.py D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\states5\s5_D46_M21_J100.npz 21 100 0.04 >> D:\choptuik-1326ser-out\logs\timing2.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\timing.py D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\states5\s5_D46_M21_J100.npz 21 100 0.04 >> D:\choptuik-1326ser-out\logs\timing2.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\timing2.log
echo done > D:\choptuik-1326ser-out\run\timing2.exit
