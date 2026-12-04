@echo off
start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH JOBS=1; cd /d/choptuik-i1098-raw-live/I1158-win2/audit-long/tools && bash run_ctl_43c8.sh" 1>> D:\choptuik-i1098-raw-live\I1158-win2\audit-long\..\long-regen\ctl_43c8.out 2>&1
