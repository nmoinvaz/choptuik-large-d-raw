# the last status lines (separated), then the last three samples
Get-Content C:\Users\nathan\Source\i1119-win\status.log | Select-Object -Last 4
"--"
Get-Content C:\Users\nathan\Source\i1119-win\mem.log | Select-Object -Last 3
