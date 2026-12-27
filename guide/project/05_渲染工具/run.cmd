@echo off
setlocal EnableExtensions DisableDelayedExpansion
chcp 65001 >nul
set "BL=%HD_BLENDER%"
if not exist "%BL%" if exist "%~dp0blender-path.txt" set /p "BL="<"%~dp0blender-path.txt"
if not exist "%BL%" set "BL=%ProgramFiles%\Blender Foundation\Blender 4.5\blender.exe"
if not exist "%BL%" set "BL=blender.exe"
set "MODE=%~1"
if "%MODE%"=="" set "MODE=probe"
if not exist "%~dp0..\本机输出\临时文件" mkdir "%~dp0..\本机输出\临时文件"
set "TEMP=%~dp0..\本机输出\临时文件"
set "TMP=%TEMP%"
set "OPTIX_CACHE_PATH=%TEMP%\optix"
set "CUDA_CACHE_PATH=%TEMP%\cuda"
if not exist "%OPTIX_CACHE_PATH%" mkdir "%OPTIX_CACHE_PATH%"
if not exist "%CUDA_CACHE_PATH%" mkdir "%CUDA_CACHE_PATH%"
set "PYTHONUTF8=1"
echo 使用 Blender  %BL%
echo 渲染模式  %MODE%
"%BL%" -b --factory-startup --disable-autoexec -t 2 --python-exit-code 7 -P "%~dp0rebuild.py" -- "%MODE%" "%~2"
if errorlevel 1 goto :error
echo 已完成，请在工程旁的“本机输出”里查看。
exit /b 0
:error
echo 渲染中断，请查看上方提示。完整帧会保留。
exit /b 1
