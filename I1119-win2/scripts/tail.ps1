# the last status lines, then the last three samples
Get-Content C:\Users\nathan\Source\i1119-run\status_build.log | Select-Object -Last 5
"--"
Get-Content C:\Users\nathan\Source\i1119-run\mem.log | Select-Object -Last 3
