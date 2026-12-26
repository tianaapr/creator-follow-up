@echo off
setlocal
set "out=%~dp0route-observed.txt"
echo Start IPv4 query>"%out%"
netsh.exe interface ipv4 show route store=active | findstr.exe /L /C:" 0.0.0.0/0 " >nul
if not errorlevel 1 (echo Active IPv4 default route present>>"%out%") else (echo Active default not matched, check secondary result>>"%out%")
route.exe print -4 | findstr.exe /R /C:"^ *0\.0\.0\.0  *0\.0\.0\.0  *" >nul
if not errorlevel 1 (echo IPv4 default entry found by route print>>"%out%") else (echo No match from route print>>"%out%")
endlocal
