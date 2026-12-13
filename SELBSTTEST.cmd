@echo off
setlocal
pushd "%~dp0" || exit /b 1
if not exist "userdata\logs" mkdir "userdata\logs" || exit /b 1
call START.cmd --check > "userdata\logs\Selbsttest.log" 2>&1
set "rc=%errorlevel%"
type "userdata\logs\Selbsttest.log"
echo Ergebnis in userdata\logs\Selbsttest.log
popd
pause
exit /b %rc%
