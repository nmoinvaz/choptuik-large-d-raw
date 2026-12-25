@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\fs.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\7_D66.npz 0.036 17:80 --L=3 --W=1000,1000,100,100,10,10 --out=D:\\choptuik-1326ser-out\\states\fs7_D66_a036.npz >> D:\choptuik-1326ser-out\logs\a036.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\fs.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\7_D66.npz 0.036 17:80 --L=3 --W=1000,1000,100,100,10,10 --out=D:\\choptuik-1326ser-out\\states\fs7_D66_a036.npz >> D:\choptuik-1326ser-out\logs\a036.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\a036.log
echo ### D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\lm.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\7_D66.npz D:\\choptuik-1326ser-out\\states\fs7_D66_a036.npz 17:80 --row=D:\choptuik-1326ser-out\rows\full7.json@crow/7_D66 --W=10:20,3:10,1:10 --out=D:\\choptuik-1326ser-out\\states\lm_7_D66_a036.npz >> D:\choptuik-1326ser-out\logs\a036.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\lm.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\7_D66.npz D:\\choptuik-1326ser-out\\states\fs7_D66_a036.npz 17:80 --row=D:\choptuik-1326ser-out\rows\full7.json@crow/7_D66 --W=10:20,3:10,1:10 --out=D:\\choptuik-1326ser-out\\states\lm_7_D66_a036.npz >> D:\choptuik-1326ser-out\logs\a036.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\a036.log
echo done > D:\choptuik-1326ser-out\run\a036.exit
