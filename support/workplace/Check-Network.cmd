@echo off
setlocal
set "LabDir=%~dp0"
echo Checking Windows network configuration. No network changes or sign-ins.
echo Waiting for Windows route provider>"%~dp0route-result.txt"
echo Waiting for Windows VPN provider>"%~dp0vpn-result.txt"
start "" /b powershell.exe -NoLogo -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; try { $t=@(Get-NetRoute -AddressFamily IPv4 -PolicyStore ActiveStore -ErrorAction Stop); $routes=@($t | Where-Object {$_.DestinationPrefix -eq '0.0.0.0/0'}); $s='Active IPv4 default routes: '+$routes.Count } catch { $s='Route query unavailable' }; [IO.File]::WriteAllText((Join-Path $env:LabDir 'route-result.txt'),$s)"
powershell.exe -NoLogo -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; try { $v=@(Get-VpnConnection -ErrorAction Stop); $s='Current user VPN profiles: '+$v.Count+' / Connected: '+@($v | Where-Object {$_.ConnectionStatus -eq 'Connected'}).Count } catch { $s='VPN query unavailable' }; [IO.File]::WriteAllText((Join-Path $env:LabDir 'vpn-result.txt'),$s)"
endlocal
