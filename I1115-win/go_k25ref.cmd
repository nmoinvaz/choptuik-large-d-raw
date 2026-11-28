@echo off
rem #1115 R4 root of the refined K25 (k_c 127, D 23): 1 thread, BelowNormal, started by WMI (conhost.exe --headless cmd.exe /c this file). Order: t5 hc 2026-11-28.
set "PATH=C:\Program Files\Git\usr\bin;C:\Program Files\Git\mingw64\bin;C:\Program Files\Git\cmd;%PATH%"
set "PYTHONDONTWRITEBYTECODE=1"
set "PYTHONPATH=C:\Users\nathan\Source\i1102_1025\site"
set "OPENBLAS_NUM_THREADS=1"
set "MKL_NUM_THREADS=1"
set "RAYON_NUM_THREADS=1"
set "D18_DIR=C:\Users\nathan\Source\choptuik-i1111\solver\matter"
set "PY=C:\Users\nathan\Source\venv-md510\Scripts\python.exe"
set "OUT=C:\Users\nathan\Source\choptuik-large-d-raw-754\I1115-win"
cd /d C:\Users\nathan\Source\choptuik-i1111\solver\matter
"%PY%" -c "import datetime;print(datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'))" > "%OUT%\root_k25ref.start"
start "" /wait /belownormal /b "%PY%" -u "%OUT%\run_capped.py" 57600 "%PY%" -u i1101_weakdir.py root "%OUT%\in\k25ref_it1.npy" 0.10 0.22 "%OUT%\root_k25ref.jsonl" --tol=1e-6 --b12=rust --b12_threads=1 > "%OUT%\root_k25ref.log" 2>&1
set "RC=%errorlevel%"
echo %RC%> "%OUT%\root_k25ref.exit"
"%PY%" -c "import datetime;print(datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'))" > "%OUT%\root_k25ref.end"
rem exit 2 (refused: no robust sign change at the ends): one rerun with the bracket 0.02 0.25
if not "%RC%"=="2" goto done
"%PY%" -c "import datetime;print(datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'))" > "%OUT%\root_k25ref_wide.start"
start "" /wait /belownormal /b "%PY%" -u "%OUT%\run_capped.py" 57600 "%PY%" -u i1101_weakdir.py root "%OUT%\in\k25ref_it1.npy" 0.02 0.25 "%OUT%\root_k25ref_wide.jsonl" --tol=1e-6 --b12=rust --b12_threads=1 > "%OUT%\root_k25ref_wide.log" 2>&1
set "RC2=%errorlevel%"
echo %RC2%> "%OUT%\root_k25ref_wide.exit"
"%PY%" -c "import datetime;print(datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'))" > "%OUT%\root_k25ref_wide.end"
:done
