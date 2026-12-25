@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\lf7_17_130.npz 17:130 --it=30 --out=D:\choptuik-1326ser-out\states\p7c_D66 >> D:\choptuik-1326ser-out\logs\p7c.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\lf7_17_130.npz 17:130 --it=30 --out=D:\choptuik-1326ser-out\states\p7c_D66 >> D:\choptuik-1326ser-out\logs\p7c.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\p7c.log
echo done > D:\choptuik-1326ser-out\run\p7c.exit
