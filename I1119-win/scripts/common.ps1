# #1119 step 3 on surface-laptop-4: shared helpers. Everything of mine lives under $w. Free RAM is the rule here (t5).
$src = "C:\Users\nathan\Source"
$w = "$src\i1119-win"
function Utc { (Get-Date).ToUniversalTime().ToString("yyyy-MM-dd HH:mm:ss") }
function FreeGB { [math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1MB, 1) }
