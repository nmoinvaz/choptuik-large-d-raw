@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\lm.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\6_D74.npz D:\\choptuik-1326ser-out\\states\p6_D74_17_80.npz 17:80 --W=10:6,1:4 --out=D:\\choptuik-1326ser-out\\states\lm2_6check_D74.npz >> D:\choptuik-1326ser-out\logs\lm6e.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\lm.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\6_D74.npz D:\\choptuik-1326ser-out\\states\p6_D74_17_80.npz 17:80 --W=10:6,1:4 --out=D:\\choptuik-1326ser-out\\states\lm2_6check_D74.npz >> D:\choptuik-1326ser-out\logs\lm6e.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\lm6e.log
echo done > D:\choptuik-1326ser-out\run\lm6e.exit
