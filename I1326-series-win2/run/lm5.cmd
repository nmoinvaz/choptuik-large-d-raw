@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\lm.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\7_D66.npz D:\\choptuik-1326ser-out\\states\lm5_start_D66.npz 17:120 --row=D:\choptuik-1326ser-out\rows\full7.json@crow/7_D66 --W=3:30,1:30,0.1:30 --out=D:\\choptuik-1326ser-out\\states\lm5_7row_D66.npz >> D:\choptuik-1326ser-out\logs\lm5.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\lm.py D:\\choptuik-1326ser-out\\full_in\\I1326-ladder\\states\7_D66.npz D:\\choptuik-1326ser-out\\states\lm5_start_D66.npz 17:120 --row=D:\choptuik-1326ser-out\rows\full7.json@crow/7_D66 --W=3:30,1:30,0.1:30 --out=D:\\choptuik-1326ser-out\\states\lm5_7row_D66.npz >> D:\choptuik-1326ser-out\logs\lm5.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\lm5.log
echo done > D:\choptuik-1326ser-out\run\lm5.exit
