@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_v.py go D:\choptuik-1326ser-out\states\c5_21_100_46.npz 21:100:0.037:46 --out=D:\choptuik-1326ser-out\states\r37c5 >> D:\choptuik-1326ser-out\logs\a37a.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\c5_21_100_46.npz 21:100:0.037:46 --out=D:\choptuik-1326ser-out\states\r37c5 >> D:\choptuik-1326ser-out\logs\a37a.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\a37a.log
echo ### conv_v.py go D:\choptuik-1326ser-out\states\c4_21_100_46.npz 21:100:0.037:46 --out=D:\choptuik-1326ser-out\states\r37c4 >> D:\choptuik-1326ser-out\logs\a37a.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\c4_21_100_46.npz 21:100:0.037:46 --out=D:\choptuik-1326ser-out\states\r37c4 >> D:\choptuik-1326ser-out\logs\a37a.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\a37a.log
echo ### D:\choptuik-1326ser-out\scripts\multi.py 6 45 21:100 --a=0.037 --pre=r37 --ref=21_100 --laws=sqrt,1/(n+2) >> D:\choptuik-1326ser-out\logs\a37a.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\multi.py 6 45 21:100 --a=0.037 --pre=r37 --ref=21_100 --laws=sqrt,1/(n+2) >> D:\choptuik-1326ser-out\logs\a37a.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\a37a.log
echo done > D:\choptuik-1326ser-out\run\a37a.exit
