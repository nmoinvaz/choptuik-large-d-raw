@echo off
start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH JOBS=6; cd /d/choptuik-i1098-raw-live/I1158-win2/audit-long/tools && bash run_la_numpy.sh" 1>> D:\choptuik-i1098-raw-live\I1158-win2\audit-long\la_numpy.out 2>&1
