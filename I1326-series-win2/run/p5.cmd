@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### next_solution.py 5 17:80 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz --law=n --want=1.903049310402 --out=D:\choptuik-1326ser-out\states\p5_law1.npz >> D:\choptuik-1326ser-out\logs\p5.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py 5 17:80 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz --law=n --want=1.903049310402 --out=D:\choptuik-1326ser-out\states\p5_law1.npz >> D:\choptuik-1326ser-out\logs\p5.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\p5.log
echo ### next_solution.py 5 17:80 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz --law=1/(n+1) --want=1.903049310402 --out=D:\choptuik-1326ser-out\states\p5_law2.npz >> D:\choptuik-1326ser-out\logs\p5.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py 5 17:80 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz --law=1/(n+1) --want=1.903049310402 --out=D:\choptuik-1326ser-out\states\p5_law2.npz >> D:\choptuik-1326ser-out\logs\p5.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\p5.log
echo ### next_solution.py 5 17:80 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz --law=1/(n+2) --want=1.903049310402 --out=D:\choptuik-1326ser-out\states\p5_law3.npz >> D:\choptuik-1326ser-out\logs\p5.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py 5 17:80 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz --law=1/(n+2) --want=1.903049310402 --out=D:\choptuik-1326ser-out\states\p5_law3.npz >> D:\choptuik-1326ser-out\logs\p5.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\p5.log
echo ### next_solution.py 5 17:80 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz --law=sqrt --want=1.903049310402 --out=D:\choptuik-1326ser-out\states\p5_law4.npz >> D:\choptuik-1326ser-out\logs\p5.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py 5 17:80 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz --law=sqrt --want=1.903049310402 --out=D:\choptuik-1326ser-out\states\p5_law4.npz >> D:\choptuik-1326ser-out\logs\p5.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\p5.log
echo done > D:\choptuik-1326ser-out\run\p5.exit
