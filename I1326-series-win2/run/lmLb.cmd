@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\lm.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\7_D74.npz D:\\choptuik-1326ser-out\\states\fs7_D74_L3.npz 17:80 --W=100:30,10:30,1:30 --out=D:\\choptuik-1326ser-out\\states\lm2_7fromL3_D74.npz >> D:\choptuik-1326ser-out\logs\lmLb.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\lm.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\7_D74.npz D:\\choptuik-1326ser-out\\states\fs7_D74_L3.npz 17:80 --W=100:30,10:30,1:30 --out=D:\\choptuik-1326ser-out\\states\lm2_7fromL3_D74.npz >> D:\choptuik-1326ser-out\logs\lmLb.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\lmLb.log
echo done > D:\choptuik-1326ser-out\run\lmLb.exit
