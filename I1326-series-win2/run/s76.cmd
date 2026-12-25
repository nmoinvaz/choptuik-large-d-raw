@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\bl74_3.npz --D=76 --delta=1 --out=D:\choptuik-1326ser-out\states\bl76_3.npz >> D:\choptuik-1326ser-out\logs\s76.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\bl74_3.npz --D=76 --delta=1 --out=D:\choptuik-1326ser-out\states\bl76_3.npz >> D:\choptuik-1326ser-out\logs\s76.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\s76.log
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\bl74_4.npz --D=76 --delta=1 --out=D:\choptuik-1326ser-out\states\bl76_4.npz >> D:\choptuik-1326ser-out\logs\s76.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\bl74_4.npz --D=76 --delta=1 --out=D:\choptuik-1326ser-out\states\bl76_4.npz >> D:\choptuik-1326ser-out\logs\s76.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\s76.log
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\bl74_5.npz --D=76 --delta=1 --out=D:\choptuik-1326ser-out\states\bl76_5.npz >> D:\choptuik-1326ser-out\logs\s76.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\bl74_5.npz --D=76 --delta=1 --out=D:\choptuik-1326ser-out\states\bl76_5.npz >> D:\choptuik-1326ser-out\logs\s76.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\s76.log
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\bl74_6.npz --D=76 --delta=1 --out=D:\choptuik-1326ser-out\states\bl76_6.npz >> D:\choptuik-1326ser-out\logs\s76.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\bl74_6.npz --D=76 --delta=1 --out=D:\choptuik-1326ser-out\states\bl76_6.npz >> D:\choptuik-1326ser-out\logs\s76.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\s76.log
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\bl74_7.npz --D=76 --delta=1 --out=D:\choptuik-1326ser-out\states\bl76_7.npz >> D:\choptuik-1326ser-out\logs\s76.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\bl74_7.npz --D=76 --delta=1 --out=D:\choptuik-1326ser-out\states\bl76_7.npz >> D:\choptuik-1326ser-out\logs\s76.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\s76.log
echo done > D:\choptuik-1326ser-out\run\s76.exit
