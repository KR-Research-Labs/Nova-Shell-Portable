@echo off
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0" || exit /b 1
set "PYTHONHOME="
set "PYTHONPATH="
set "PYTHONSAFEPATH="
set "PYTHONNOUSERSITE=1"
set "PYTHONUTF8=1"
set "PYTHONDONTWRITEBYTECODE=1"
set "PIP_NO_INDEX=1"
set "PIP_DISABLE_PIP_VERSION_CHECK=1"
set "PATH=%CD%\runtime;%CD%\toolchains\w64devkit\bin;%PATH%"
if not exist "runtime\python.exe" goto incomplete
if not exist "runtime\Lib\site-packages\torch\lib\torch_cpu.dll" goto incomplete
if not exist "nova_shell.py" goto incomplete
"runtime\python.exe" -I -B -X utf8 portable_data.py
if errorlevel 1 goto failed
set "ATHERIA_HOME=%CD%\Atheria"
set "TORCH_HOME=%CD%\userdata\cache\torch"
set "ZIG_GLOBAL_CACHE_DIR=%CD%\userdata\cache\zig"
set "ZIG_LOCAL_CACHE_DIR=%CD%\userdata\cache\zig-local"
set "PYOPENCL_CACHE_DIR=%CD%\userdata\cache\opencl"
if /i "%~1"=="--check" goto check
if "%~1"=="" echo Nova-shell Portable R12 - Windows x64 - Python 3.12.10 - Torch CPU
"runtime\python.exe" -s -X utf8 -m nova_shell %*
goto result
:check
"runtime\python.exe" -s -X utf8 portable_check.py
goto result
:incomplete
echo Ordner unvollstaendig. ZIP vollstaendig entpacken und START.cmd im Zielordner starten.
set "rc=1"
goto failed
:result
set "rc=%errorlevel%"
if "%rc%"=="0" goto done
:failed
echo Start oder Befehl fehlgeschlagen. Siehe Hinweise in LIESMICH.txt.
if "%~1"=="" pause
:done
popd
exit /b %rc%
