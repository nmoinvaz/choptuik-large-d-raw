@echo off
set OPENBLAS_NUM_THREADS=3
set OMP_NUM_THREADS=3
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\blend.py --D=74 --a=0.030 --J=110 --n=8 --laws=1/(n+1),sqrt,n,1/(n+2) --out=D:\choptuik-1326ser-out\states\bl74 3=D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\walk3_M13\D60.66666667.npz,D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\walk3_M13\D90.npz 4=D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\walk4_M17\D60.66666667.npz,D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\walk4_M17\D90.npz 5=D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\walk5_M17\D72.4.npz 6=D:\choptuik-1326ser-out\states\walk6\D74.npz 7=D:\choptuik-1326ser-out\states\walk7\D74.npz >> D:\choptuik-1326ser-out\logs\bl74.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\blend.py --D=74 --a=0.030 --J=110 --n=8 --laws=1/(n+1),sqrt,n,1/(n+2) --out=D:\choptuik-1326ser-out\states\bl74 3=D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\walk3_M13\D60.66666667.npz,D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\walk3_M13\D90.npz 4=D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\walk4_M17\D60.66666667.npz,D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\walk4_M17\D90.npz 5=D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610\walk5_M17\D72.4.npz 6=D:\choptuik-1326ser-out\states\walk6\D74.npz 7=D:\choptuik-1326ser-out\states\walk7\D74.npz >> D:\choptuik-1326ser-out\logs\bl74.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\bl74.log
echo done > D:\choptuik-1326ser-out\run\bl74.exit
