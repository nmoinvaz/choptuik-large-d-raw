@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\polish.py D:\\choptuik-1326ser-out\\states\p030_D66_17_110.npz 17:130,17:150,17:170 --it=20 --out=D:\\choptuik-1326ser-out\\states\j030_D66 >> D:\choptuik-1326ser-out\logs\j030.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\polish.py D:\\choptuik-1326ser-out\\states\p030_D66_17_110.npz 17:130,17:150,17:170 --it=20 --out=D:\\choptuik-1326ser-out\\states\j030_D66 >> D:\choptuik-1326ser-out\logs\j030.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\j030.log
echo done > D:\choptuik-1326ser-out\run\j030.exit
