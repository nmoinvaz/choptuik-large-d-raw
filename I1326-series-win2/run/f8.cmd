@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\blend.py --D=74 --a=0.030 --M=21 --J=130 --out=D:\choptuik-1326ser-out\states\m21 3=D:\choptuik-1326ser-out\states\bl74_3.npz 4=D:\choptuik-1326ser-out\states\bl74_4.npz 5=D:\choptuik-1326ser-out\states\bl74_5.npz >> D:\choptuik-1326ser-out\logs\f8.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\blend.py --D=74 --a=0.030 --M=21 --J=130 --out=D:\choptuik-1326ser-out\states\m21 3=D:\choptuik-1326ser-out\states\bl74_3.npz 4=D:\choptuik-1326ser-out\states\bl74_4.npz 5=D:\choptuik-1326ser-out\states\bl74_5.npz >> D:\choptuik-1326ser-out\logs\f8.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\f8.log
echo done > D:\choptuik-1326ser-out\run\f8.exit
