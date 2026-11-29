Set-Location C:\Users\nathan\Source\choptuik-i1119-mem
git branch --show-current
git log --oneline -3
git diff hp/Cargo.toml
git diff --stat | Select-Object -Last 3
git cat-file -t aaf596f5
git cat-file -t e94cc905
Get-ChildItem C:\Users\nathan\Source\i1119-run | Select-Object Name | Format-Wide -Column 4
Get-Process rustc, cargo, maturin, python -ErrorAction SilentlyContinue | Select-Object Id, ProcessName, @{n='GB';e={[math]::Round($_.WorkingSet64/1GB,1)}} | Format-Table -HideTableHeaders
