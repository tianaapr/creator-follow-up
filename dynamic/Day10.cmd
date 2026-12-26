@echo off
setlocal
set "D=C:\Users\Public\Documents\CreatorOpsLab"
if not exist "%D%" mkdir "%D%" || exit /b 1
copy /y "%~dp0day10.csv" "%D%\visits.tmp" >nul || exit /b 1
move /y "%D%\visits.tmp" "%D%\visits.csv" >nul || exit /b 1
echo Select Home - Refresh in CreatorDynamic.
