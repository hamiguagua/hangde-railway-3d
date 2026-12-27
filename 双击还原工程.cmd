@echo off
setlocal EnableExtensions DisableDelayedExpansion
chcp 65001 >nul
set "PYTHONUTF8=1"
pushd "%~dp0" || exit /b 2
set "PYCMD="
if defined HD_PYTHON if exist "%HD_PYTHON%" set "PYCMD=%HD_PYTHON%"
if not defined PYCMD if exist "%ProgramFiles%\Blender Foundation\Blender 4.5\4.5\python\bin\python.exe" set "PYCMD=%ProgramFiles%\Blender Foundation\Blender 4.5\4.5\python\bin\python.exe"
if not defined PYCMD if defined HD_BLENDER for %%F in ("%HD_BLENDER%") do if exist "%%~dpF4.5\python\bin\python.exe" set "PYCMD=%%~dpF4.5\python\bin\python.exe"
if defined PYCMD (
  "%PYCMD%" -B -X utf8 restore.py --menu
  goto done
)
py -3 -c "import sys;sys.exit(sys.version_info < (3,9))" >nul 2>nul
if not errorlevel 1 (
  py -3 -B -X utf8 restore.py --menu
  goto done
)
python -c "import sys;sys.exit(sys.version_info < (3,9))" >nul 2>nul
if errorlevel 1 goto missing
python -B -X utf8 restore.py --menu
:done
set "RESULT=%ERRORLEVEL%"
popd
pause
exit /b %RESULT%
:missing
echo 需要 Python 3.9 或更高版本。请参阅 docs\01-restore.md，也可以手动解压 01 包。
popd
pause
exit /b 1
