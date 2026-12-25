@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\bl74_n8_1-(n+1).npz 21:110 --it=15 --out=D:\choptuik-1326ser-out\states\r1679 >> D:\choptuik-1326ser-out\logs\r1679.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\polish.py D:\choptuik-1326ser-out\states\bl74_n8_1-(n+1).npz 21:110 --it=15 --out=D:\choptuik-1326ser-out\states\r1679 >> D:\choptuik-1326ser-out\logs\r1679.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\r1679.log
echo done > D:\choptuik-1326ser-out\run\r1679.exit
