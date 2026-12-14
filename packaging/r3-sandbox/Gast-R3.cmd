@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "ZIP=C:\NovaInput\Nova-shell-0.8.32-Windows-x64-Portable-R3.zip"
set "SHA=41c74959d7238ca9cb275d9beca45333bfe5b3c66044a62bed61ebd186b8ba27"
if exist "C:\NovaTest" goto used
echo [1/4] Netzwerk und SHA-256 pruefen
powershell.exe -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; if ([Net.NetworkInformation.NetworkInterface]::GetIsNetworkAvailable()) {throw 'Aktives Netzwerk'}; if ((Get-FileHash -LiteralPath $env:ZIP -Algorithm SHA256).Hash -ne $env:SHA) {throw 'Falsche R3-Pruefsumme'}"
if errorlevel 1 goto fail
echo [2/4] Lokal entpacken
mkdir C:\NovaTest || goto fail
tar.exe -xf "%ZIP%" -C C:\NovaTest || goto fail
cd /d C:\NovaTest\Nova-shell || goto fail
echo [3/4] Selbsttest inklusive R3
call START.cmd --check
if errorlevel 1 goto fail
echo [4/4] R3-Test erfolgreich. Nova Shell startet.
call START.cmd
exit /b %errorlevel%
:used
echo Bitte eine frische Sandbox verwenden. Vorhandene Daten vorher sichern.
exit /b 1
:fail
echo R3-Test fehlgeschlagen. Letzte Meldung pruefen.
exit /b 1
