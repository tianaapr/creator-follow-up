@echo off
setlocal
set "DeskLab=%~dp0"
echo Windows training checks only. No accounts or settings will change.
powershell.exe -NoLogo -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; 'PowerShell '+$PSVersionTable.PSVersion.Major+'.'+$PSVersionTable.PSVersion.Minor; 'Windows build family 11 or later: '+([Environment]::OSVersion.Version.Build -ge 22000); 'Loopback resolves: '+(@([Net.Dns]::GetHostAddresses('localhost') | Where-Object {[Net.IPAddress]::IsLoopback($_)}).Count -gt 0); 'DNS Client running: '+((Get-Service Dnscache).Status -eq 'Running'); 'IPv4 stack available: '+[Net.Sockets.Socket]::OSSupportsIPv4; 'Network interface available: '+[Net.NetworkInformation.NetworkInterface]::GetIsNetworkAvailable(); try { 'IPv4 default route present: '+(@(Get-NetRoute -AddressFamily IPv4 -DestinationPrefix '0.0.0.0/0' -ErrorAction Stop).Count -gt 0) } catch { 'Default route check unavailable' }; try { $null=Get-VpnConnection -ErrorAction Stop; 'Windows VPN profile query completed' } catch { 'Windows VPN profile query unavailable' }; try { 'Microsoft Learn name resolution: '+([Net.Dns]::GetHostAddresses('learn.microsoft.com').Length -gt 0) } catch { 'Microsoft Learn name resolution failed' }" > "%~dp0device-check.txt" 2>&1
if errorlevel 1 exit /b 1
powershell.exe -NoLogo -NoProfile -NonInteractive -File "%~dp0Review-Access.ps1" > "%~dp0access-check.txt" 2>&1
if errorlevel 1 exit /b 1
echo Finished. Inspect device-check.txt and access-check.txt in this folder.
endlocal
