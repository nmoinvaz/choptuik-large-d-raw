@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\fs.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\7_D74.npz 0.045 17:80 --L=2 --show=1 --out=D:\\choptuik-1326ser-out\\states\fs7_D74_L2.npz >> D:\choptuik-1326ser-out\logs\fs7_74_L2.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\fs.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\7_D74.npz 0.045 17:80 --L=2 --show=1 --out=D:\\choptuik-1326ser-out\\states\fs7_D74_L2.npz >> D:\choptuik-1326ser-out\logs\fs7_74_L2.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\fs7_74_L2.log
echo done > D:\choptuik-1326ser-out\run\fs7_74_L2.exit
