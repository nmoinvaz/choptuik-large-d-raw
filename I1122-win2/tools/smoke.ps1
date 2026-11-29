$R = "C:\Users\nathan\Source\i1122"
$py = "$R\venv\Scripts\python.exe"
$whl = (Get-ChildItem "$R\dist_A\hpkernel-*.whl" | Select-Object -First 1).FullName
$site = "$R\site_A"
if (Test-Path $site) { "site_A exists, contents:"; Get-ChildItem $site | Select-Object -First 5 | ForEach-Object { $_.Name } }
New-Item -ItemType Directory -Force $site | Out-Null
& $py -m zipfile -e $whl $site
$env:PYTHONPATH = $site
& $py -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" 2>&1 | Out-File "$R\out_A\site.txt"
Get-Content "$R\out_A\site.txt"
