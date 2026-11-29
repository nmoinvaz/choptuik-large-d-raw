$src = "C:\Users\nathan\Source\i1122\out_A"; $dst = "C:\Users\nathan\Source\i1122\out_A_utf8"
New-Item -ItemType Directory -Force $dst | Out-Null
foreach ($f in Get-ChildItem $src -File) {
  $t = Get-Content $f.FullName -Raw
  if ($null -eq $t) { $t = "" }
  [System.IO.File]::WriteAllText("$dst\$($f.Name)", $t, (New-Object System.Text.UTF8Encoding($false)))
}
Get-ChildItem $dst | ForEach-Object { "$($_.Name) $($_.Length)" }
