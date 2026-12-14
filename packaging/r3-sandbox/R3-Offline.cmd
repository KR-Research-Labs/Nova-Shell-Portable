@echo off
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0" || exit /b 1
if not exist "Nova-shell-0.8.32-Windows-x64-Portable-R3.zip" goto missing
if not exist "Gast-R3.cmd" goto missing
if not exist "Offline.xml" goto missing
powershell.exe -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; [xml]$x=Get-Content -Raw -LiteralPath 'Offline.xml'; $x.Configuration.MappedFolders.MappedFolder.HostFolder=(Get-Location).Path; $p=Join-Path $env:TEMP ('NovaR3-'+[guid]::NewGuid().ToString()+'.wsb'); $x.Save($p); Start-Process -FilePath $p"
if errorlevel 1 goto failed
popd
exit /b 0
:missing
echo Die R3-Vollversion als ZIP neben den entpackten Sandbox-Starter legen.
:failed
echo Windows Sandbox konnte nicht gestartet werden.
pause
popd
exit /b 1
