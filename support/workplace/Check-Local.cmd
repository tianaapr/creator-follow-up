@echo off
setlocal
set "DeskLab=%~dp0"
echo Training copy only. Local checks and fictional tickets.
powershell.exe -NoLogo -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; $p=$env:DeskLab; $r=@(Import-Csv -LiteralPath (Join-Path $p 'requests.csv')); if ($r.Count -ne 20 -or @($r.Ticket | Sort-Object -Unique).Count -ne 20) {throw 'Expected 20 distinct tickets'}; 'PowerShell '+$PSVersionTable.PSVersion.Major+'.'+$PSVersionTable.PSVersion.Minor; 'Distinct fictional requests: '+$r.Count; $r | Group-Object Action | Sort-Object Name | ForEach-Object {$_.Name+' '+$_.Count}; 'Pending approval: '+@($r | Where-Object {$_.Approved -eq 'No'}).Count; $up=@([Net.NetworkInformation.NetworkInterface]::GetAllNetworkInterfaces() | Where-Object {$_.OperationalStatus -eq 'Up' -and $_.NetworkInterfaceType -ne 'Loopback'}); 'Non-loopback interface up: '+($up.Count -gt 0); 'Gateway configured on active interface: '+(@($up | Where-Object {$_.GetIPProperties().GatewayAddresses.Count -gt 0}).Count -gt 0); 'Resolver configured on active interface: '+(@($up | Where-Object {$_.GetIPProperties().DnsAddresses.Count -gt 0}).Count -gt 0); 'Loopback name resolves locally: '+(@([Net.Dns]::GetHostAddresses('localhost') | Where-Object {[Net.IPAddress]::IsLoopback($_)}).Count -gt 0); 'Local checks complete'" > "%~dp0local-summary.txt" 2>&1
if errorlevel 1 exit /b 1
powershell.exe -NoLogo -NoProfile -NonInteractive -File "%~dp0Review-Access.ps1" > "%~dp0local-access.txt" 2>&1
if errorlevel 1 exit /b 1
endlocal
