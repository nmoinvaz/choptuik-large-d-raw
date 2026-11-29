Get-FileHash C:\Users\nathan\Source\i1119-run\S*.npz -Algorithm SHA256 | ForEach-Object { "{0} {1}" -f $_.Hash.ToLower(), (Split-Path $_.Path -Leaf) }
