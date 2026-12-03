@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "MAIN="
for %%F in (*.tex) do (
  if defined MAIN (
    echo Multiple TeX entry files found.
    exit /b 1
  )
  set "MAIN=%%F"
)
if not defined MAIN exit /b 1
xelatex -interaction=nonstopmode -halt-on-error "%MAIN%" || exit /b 1
xelatex -interaction=nonstopmode -halt-on-error "%MAIN%" || exit /b 1
