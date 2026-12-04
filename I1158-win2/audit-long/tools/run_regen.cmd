@echo off
start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH JOBS=6; cd /d/choptuik-i1098-raw-live/I1158-win2/audit-long/tools && bash run_regen.sh" 1>> D:\choptuik-i1098-raw-live\I1158-win2\audit-long\..\long-regen\regen.out 2>&1
