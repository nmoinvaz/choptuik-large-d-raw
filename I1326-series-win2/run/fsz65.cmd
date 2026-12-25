@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\fsz.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\6_D46.npz D:\\choptuik-1326ser-out\\states\c5_17_80_46.npz 17:80 --out=D:\\choptuik-1326ser-out\\states\fsz_6from5.npz >> D:\choptuik-1326ser-out\logs\fsz65.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\fsz.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\6_D46.npz D:\\choptuik-1326ser-out\\states\c5_17_80_46.npz 17:80 --out=D:\\choptuik-1326ser-out\\states\fsz_6from5.npz >> D:\choptuik-1326ser-out\logs\fsz65.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\fsz65.log
echo done > D:\choptuik-1326ser-out\run\fsz65.exit
