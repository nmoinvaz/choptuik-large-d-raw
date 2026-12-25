@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\polish.py D:\\choptuik-1326ser-out\\states\lm6_start_D66.npz 17:120 --it=40 --out=D:\\choptuik-1326ser-out\\states\p_lm6_D66 >> D:\choptuik-1326ser-out\logs\pl7.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\polish.py D:\\choptuik-1326ser-out\\states\lm6_start_D66.npz 17:120 --it=40 --out=D:\\choptuik-1326ser-out\\states\p_lm6_D66 >> D:\choptuik-1326ser-out\logs\pl7.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\pl7.log
echo done > D:\choptuik-1326ser-out\run\pl7.exit
