@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\table.py six=D:\choptuik-1326ser-out\states\i6_D74_17_130.npz six=D:\choptuik-1326ser-out\states\i6_D74_21_130.npz seven=D:\choptuik-1326ser-out\states\walk7\D74.npz seven=D:\choptuik-1326ser-out\states\i7_D74_21_130.npz seven=D:\choptuik-1326ser-out\states\i7_D74_25_130.npz eight=D:\choptuik-1326ser-out\states\ls8b_D74.npz eight=D:\choptuik-1326ser-out\states\ls8_21.npz eight=D:\choptuik-1326ser-out\states\w8_J150.npz >> D:\choptuik-1326ser-out\logs\td.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\table.py six=D:\choptuik-1326ser-out\states\i6_D74_17_130.npz six=D:\choptuik-1326ser-out\states\i6_D74_21_130.npz seven=D:\choptuik-1326ser-out\states\walk7\D74.npz seven=D:\choptuik-1326ser-out\states\i7_D74_21_130.npz seven=D:\choptuik-1326ser-out\states\i7_D74_25_130.npz eight=D:\choptuik-1326ser-out\states\ls8b_D74.npz eight=D:\choptuik-1326ser-out\states\ls8_21.npz eight=D:\choptuik-1326ser-out\states\w8_J150.npz >> D:\choptuik-1326ser-out\logs\td.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\td.log
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\ls8b_D74.npz --D=76 --out=D:\choptuik-1326ser-out\states\w8_D76.npz >> D:\choptuik-1326ser-out\logs\td.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\ls8b_D74.npz --D=76 --out=D:\choptuik-1326ser-out\states\w8_D76.npz >> D:\choptuik-1326ser-out\logs\td.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\td.log
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\w8_D76.npz --D=78 --out=D:\choptuik-1326ser-out\states\w8_D78.npz >> D:\choptuik-1326ser-out\logs\td.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\w8_D76.npz --D=78 --out=D:\choptuik-1326ser-out\states\w8_D78.npz >> D:\choptuik-1326ser-out\logs\td.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\td.log
echo done > D:\choptuik-1326ser-out\run\td.exit
