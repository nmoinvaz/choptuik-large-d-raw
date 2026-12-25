@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### next_solution.py 6 21:60 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz,5=D:\choptuik-1326ser-out\states\c5_17_80_46.npz --law=sqrt --a=0.045 --dry=1 --out=D:\choptuik-1326ser-out\states\blend6_21.npz >> D:\choptuik-1326ser-out\logs\m21b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py 6 21:60 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz,5=D:\choptuik-1326ser-out\states\c5_17_80_46.npz --law=sqrt --a=0.045 --dry=1 --out=D:\choptuik-1326ser-out\states\blend6_21.npz >> D:\choptuik-1326ser-out\logs\m21b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\m21b.log
echo ### conv_v.py go D:\choptuik-1326ser-out\states\blend6_21.npz 21:60:0.045:46 --out=D:\choptuik-1326ser-out\states\nb6 --show=1 >> D:\choptuik-1326ser-out\logs\m21b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\blend6_21.npz 21:60:0.045:46 --out=D:\choptuik-1326ser-out\states\nb6 --show=1 >> D:\choptuik-1326ser-out\logs\m21b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\m21b.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 21:60 --a=0.045 --L=2 --base=D:\choptuik-1326ser-out\states\blend6_21.npz --go=1 --show=1 --out=D:\choptuik-1326ser-out\states\m21b.npz >> D:\choptuik-1326ser-out\logs\m21b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 21:60 --a=0.045 --L=2 --base=D:\choptuik-1326ser-out\states\blend6_21.npz --go=1 --show=1 --out=D:\choptuik-1326ser-out\states\m21b.npz >> D:\choptuik-1326ser-out\logs\m21b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\m21b.log
echo done > D:\choptuik-1326ser-out\run\m21b.exit
