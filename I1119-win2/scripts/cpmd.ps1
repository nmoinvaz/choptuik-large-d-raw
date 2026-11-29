$src = "C:\Users\nathan\Source"
foreach ($v in "venv-md510", "venv-i1058b", "venv-i1078") {
    $d = "$src\$v\Lib\site-packages\multidouble"
    "{0}: {1}" -f $v, ((Get-ChildItem $d -Filter *.pyd | ForEach-Object { $_.Name }) -join ", ")
    (Get-Content "$src\$v\pyvenv.cfg" | Select-String "version") -join " "
}
New-Item -ItemType Directory -Force -Path "$src\i1119-run\site_md" | Out-Null
Copy-Item "$src\venv-md510\Lib\site-packages\multidouble" "$src\i1119-run\site_md\" -Recurse -Force
Get-ChildItem "$src\i1119-run\site_md\multidouble" | Select-Object Name, Length
& "$src\venv-i1058\Scripts\python.exe" -c "import sys; sys.path.insert(0, r'$src\i1119-run\site_md'); import multidouble as m; print(m.__file__, [n for n in ('dd_add','dd_axpy','dd_dot','dd_from_mp','dd_norm','dd_scale','gcr','qd_axpy','two_sum') if not hasattr(m, n)])"
