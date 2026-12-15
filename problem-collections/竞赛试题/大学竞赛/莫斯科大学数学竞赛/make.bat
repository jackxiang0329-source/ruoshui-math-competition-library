@echo off
setlocal
cd /d "%~dp0" || exit /b 1
if "%~1"=="" (
  for %%F in (*.tex) do (
    call :build "%%F" || exit /b 1
  )
) else (
  call :build "%~1" || exit /b 1
)
exit /b 0
:build
if not exist "%~1" exit /b 1
xelatex -interaction=nonstopmode -halt-on-error "%~1" || exit /b 1
xelatex -interaction=nonstopmode -halt-on-error "%~1" || exit /b 1
exit /b 0
