@echo off
rem #1112 winb: R2 chord re-solves onto R0's map (iii) and its own map (iv), then their roots, at k_c 127 D 23.0 (t5 hc 2026-11-28 16:11 UTC): one driver, BelowNormal, started by WMI (conhost.exe --headless cmd.exe /c this file).
set "PATH=C:\Program Files\Git\usr\bin;C:\Program Files\Git\mingw64\bin;C:\Program Files\Git\cmd;%PATH%"
set "PYTHONDONTWRITEBYTECODE=1"
cd /d C:\Users\nathan\Source\k127d23_1112
start "" /wait /belownormal /b C:\Users\nathan\Source\venv-md510\Scripts\python.exe -u C:\Users\nathan\Source\k127d23_1112\w127_1112_driver.py > C:\Users\nathan\Source\k127d23_1112\driver_stdout_1112.log 2>&1
