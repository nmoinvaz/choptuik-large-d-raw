@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\lm.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\7_D66.npz D:\\choptuik-1326ser-out\\states\fs7_D66_a030.npz 17:110 --row=D:\choptuik-1326ser-out\rows\full7.json@crow/7_D66 --W=10:20,3:5 --out=D:\\choptuik-1326ser-out\\states\lm110_7_D66_a030.npz >> D:\choptuik-1326ser-out\logs\l110.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\lm.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\7_D66.npz D:\\choptuik-1326ser-out\\states\fs7_D66_a030.npz 17:110 --row=D:\choptuik-1326ser-out\rows\full7.json@crow/7_D66 --W=10:20,3:5 --out=D:\\choptuik-1326ser-out\\states\lm110_7_D66_a030.npz >> D:\choptuik-1326ser-out\logs\l110.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\l110.log
echo done > D:\choptuik-1326ser-out\run\l110.exit
