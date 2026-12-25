@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\polish.py D:\\choptuik-1326ser-out\\states\fsz_6from5.npz 17:100 --out=D:\\choptuik-1326ser-out\\states\p_6from5 >> D:\choptuik-1326ser-out\logs\p65.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\wrap.py D:\\choptuik-1326ser-out\\scripts\polish.py D:\\choptuik-1326ser-out\\states\fsz_6from5.npz 17:100 --out=D:\\choptuik-1326ser-out\\states\p_6from5 >> D:\choptuik-1326ser-out\logs\p65.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\p65.log
echo done > D:\choptuik-1326ser-out\run\p65.exit
