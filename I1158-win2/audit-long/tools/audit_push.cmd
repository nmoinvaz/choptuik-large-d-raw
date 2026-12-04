@echo off
start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH; cd /d/choptuik-i1098-raw-live/I1158-win2/audit-long/tools && bash push_loop_audit_long.sh" 1>> D:\choptuik-i1098-raw-live\I1158-win2\audit-long\push_loop.stdout 2>&1
