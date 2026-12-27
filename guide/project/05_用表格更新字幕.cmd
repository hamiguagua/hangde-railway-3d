@echo off
setlocal EnableExtensions DisableDelayedExpansion
chcp 65001 >nul
set "PYEXE=%HD_PYTHON%"
if not exist "%PYEXE%" set "PYEXE=python.exe"
set "PYTHONUTF8=1"
"%PYEXE%" -B "%~dp005_渲染工具\captions.py"
set "RESULT=%ERRORLEVEL%"
if /i not "%~1"=="--quiet" pause
exit /b %RESULT%
