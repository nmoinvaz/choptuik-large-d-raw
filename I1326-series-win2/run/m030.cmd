@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\polish.py D:\\choptuik-1326ser-out\\states\p030_D66_17_110.npz 21:110,25:110 --it=20 --out=D:\\choptuik-1326ser-out\\states\m030_D66 >> D:\choptuik-1326ser-out\logs\m030.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\polish.py D:\\choptuik-1326ser-out\\states\p030_D66_17_110.npz 21:110,25:110 --it=20 --out=D:\\choptuik-1326ser-out\\states\m030_D66 >> D:\choptuik-1326ser-out\logs\m030.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\m030.log
echo done > D:\choptuik-1326ser-out\run\m030.exit
