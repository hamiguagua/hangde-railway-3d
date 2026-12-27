@echo off
setlocal EnableExtensions DisableDelayedExpansion
chcp 65001 >nul
set "HD_SHOT="
if /i not "%~1"=="--quiet" set /p "HD_SHOT=输入镜头序号 1 至 17，直接回车默认第 17 镜德清站外景  "
call "%~dp005_渲染工具\run.cmd" shot
set "RESULT=%ERRORLEVEL%"
if /i not "%~1"=="--quiet" pause
exit /b %RESULT%
