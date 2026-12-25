@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### next_solution.py 4 17:80 1=D:\choptuik-1326ser-out\states\c1_17_80_46.npz,2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz --law=n --want=1.878334678586 --out=D:\choptuik-1326ser-out\states\p4_law1.npz >> D:\choptuik-1326ser-out\logs\p4.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py 4 17:80 1=D:\choptuik-1326ser-out\states\c1_17_80_46.npz,2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz --law=n --want=1.878334678586 --out=D:\choptuik-1326ser-out\states\p4_law1.npz >> D:\choptuik-1326ser-out\logs\p4.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\p4.log
echo ### next_solution.py 4 17:80 1=D:\choptuik-1326ser-out\states\c1_17_80_46.npz,2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz --law=1/(n+1) --want=1.878334678586 --out=D:\choptuik-1326ser-out\states\p4_law2.npz >> D:\choptuik-1326ser-out\logs\p4.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py 4 17:80 1=D:\choptuik-1326ser-out\states\c1_17_80_46.npz,2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz --law=1/(n+1) --want=1.878334678586 --out=D:\choptuik-1326ser-out\states\p4_law2.npz >> D:\choptuik-1326ser-out\logs\p4.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\p4.log
echo ### next_solution.py 4 17:80 1=D:\choptuik-1326ser-out\states\c1_17_80_46.npz,2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz --law=1/(n+2) --want=1.878334678586 --out=D:\choptuik-1326ser-out\states\p4_law3.npz >> D:\choptuik-1326ser-out\logs\p4.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py 4 17:80 1=D:\choptuik-1326ser-out\states\c1_17_80_46.npz,2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz --law=1/(n+2) --want=1.878334678586 --out=D:\choptuik-1326ser-out\states\p4_law3.npz >> D:\choptuik-1326ser-out\logs\p4.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\p4.log
echo ### next_solution.py 4 17:80 1=D:\choptuik-1326ser-out\states\c1_17_80_46.npz,2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz --law=sqrt --want=1.878334678586 --out=D:\choptuik-1326ser-out\states\p4_law4.npz >> D:\choptuik-1326ser-out\logs\p4.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py 4 17:80 1=D:\choptuik-1326ser-out\states\c1_17_80_46.npz,2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz --law=sqrt --want=1.878334678586 --out=D:\choptuik-1326ser-out\states\p4_law4.npz >> D:\choptuik-1326ser-out\logs\p4.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\p4.log
echo done > D:\choptuik-1326ser-out\run\p4.exit
