@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\lmrow.py --law=1/(n+1) --n=8 --W=10:8,0.1:8,0.01:8,0.001:8 --out=D:\choptuik-1326ser-out\states\lr8b.npz 3=D:\choptuik-1326ser-out\states\bl74_3.npz 4=D:\choptuik-1326ser-out\states\bl74_4.npz 5=D:\choptuik-1326ser-out\states\bl74_5.npz 6=D:\choptuik-1326ser-out\states\bl74_6.npz 7=D:\choptuik-1326ser-out\states\bl74_7.npz >> D:\choptuik-1326ser-out\logs\lr8b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\lmrow.py --law=1/(n+1) --n=8 --W=10:8,0.1:8,0.01:8,0.001:8 --out=D:\choptuik-1326ser-out\states\lr8b.npz 3=D:\choptuik-1326ser-out\states\bl74_3.npz 4=D:\choptuik-1326ser-out\states\bl74_4.npz 5=D:\choptuik-1326ser-out\states\bl74_5.npz 6=D:\choptuik-1326ser-out\states\bl74_6.npz 7=D:\choptuik-1326ser-out\states\bl74_7.npz >> D:\choptuik-1326ser-out\logs\lr8b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\lr8b.log
echo done > D:\choptuik-1326ser-out\run\lr8b.exit
