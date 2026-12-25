@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\lmrow.py --law=1/(n+1) --n=8 --start=D:\choptuik-1326ser-out\states\lr8s.npz --W=0.01:4,0.001:4 --held-only --out=D:\choptuik-1326ser-out\states\lr8s3.npz 5=D:\choptuik-1326ser-out\states\bl74_5.npz 6=D:\choptuik-1326ser-out\states\bl74_6.npz 7=D:\choptuik-1326ser-out\states\bl74_7.npz >> D:\choptuik-1326ser-out\logs\ws3.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\lmrow.py --law=1/(n+1) --n=8 --start=D:\choptuik-1326ser-out\states\lr8s.npz --W=0.01:4,0.001:4 --held-only --out=D:\choptuik-1326ser-out\states\lr8s3.npz 5=D:\choptuik-1326ser-out\states\bl74_5.npz 6=D:\choptuik-1326ser-out\states\bl74_6.npz 7=D:\choptuik-1326ser-out\states\bl74_7.npz >> D:\choptuik-1326ser-out\logs\ws3.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ws3.log
echo ### D:\choptuik-1326ser-out\scripts\lmfree.py D:\choptuik-1326ser-out\states\lr8s3.npz 17:130 --it=9 --tol=1e-9 --out=D:\choptuik-1326ser-out\states\lf8s3.npz >> D:\choptuik-1326ser-out\logs\ws3.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\lmfree.py D:\choptuik-1326ser-out\states\lr8s3.npz 17:130 --it=9 --tol=1e-9 --out=D:\choptuik-1326ser-out\states\lf8s3.npz >> D:\choptuik-1326ser-out\logs\ws3.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ws3.log
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\lf8s3.npz --out=D:\choptuik-1326ser-out\states\w8_s3.npz >> D:\choptuik-1326ser-out\logs\ws3.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\lf8s3.npz --out=D:\choptuik-1326ser-out\states\w8_s3.npz >> D:\choptuik-1326ser-out\logs\ws3.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\ws3.log
echo done > D:\choptuik-1326ser-out\run\ws3.exit
