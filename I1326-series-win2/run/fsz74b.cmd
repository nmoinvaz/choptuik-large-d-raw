@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\polish.py D:\\choptuik-1326ser-out\\states\walk6\D74.npz 17:80 --out=D:\\choptuik-1326ser-out\\states\p6_D74 >> D:\choptuik-1326ser-out\logs\fsz74b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\polish.py D:\\choptuik-1326ser-out\\states\walk6\D74.npz 17:80 --out=D:\\choptuik-1326ser-out\\states\p6_D74 >> D:\choptuik-1326ser-out\logs\fsz74b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\fsz74b.log
echo ### D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\fsz.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\7_D74.npz D:\\choptuik-1326ser-out\\states\p6_D74_17_80.npz 17:80 --out=D:\\choptuik-1326ser-out\\states\fsz_7from6_D74.npz >> D:\choptuik-1326ser-out\logs\fsz74b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\fsz.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\7_D74.npz D:\\choptuik-1326ser-out\\states\p6_D74_17_80.npz 17:80 --out=D:\\choptuik-1326ser-out\\states\fsz_7from6_D74.npz >> D:\choptuik-1326ser-out\logs\fsz74b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\fsz74b.log
echo done > D:\choptuik-1326ser-out\run\fsz74b.exit
