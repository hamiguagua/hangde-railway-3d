@echo off
setlocal EnableExtensions DisableDelayedExpansion
chcp 65001 >nul
set "HD_STILL_FRAME="
if /i not "%~1"=="--quiet" set /p "HD_STILL_FRAME=输入第 1 至 925 帧，直接回车默认第 885 帧德清站外景  "
call "%~dp005_渲染工具\run.cmd" still
set "RESULT=%ERRORLEVEL%"
if /i not "%~1"=="--quiet" pause
exit /b %RESULT%
