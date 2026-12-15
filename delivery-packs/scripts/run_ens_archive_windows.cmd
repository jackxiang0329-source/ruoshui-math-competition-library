@echo off
setlocal EnableExtensions DisableDelayedExpansion
title ENS Ulm PDF Archive - Windows
chcp 65001 >nul 2>&1
set "SCRIPT=%~dp0run_ens_archive_windows.ps1"
echo.
echo ====================================================
echo ENS Ulm math PDF archive ^| private GitHub repository
echo ====================================================
echo.
if not exist "%SCRIPT%" (
  echo ERROR: Cannot find the companion PowerShell script:
  echo   "%SCRIPT%"
  echo Download BOTH .cmd and .ps1 files into the same folder.
  goto FAIL
)
where powershell.exe >nul 2>&1
if errorlevel 1 (
  echo ERROR: Windows PowerShell was not found.
  goto FAIL
)
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%SCRIPT%"
if errorlevel 1 goto FAIL
echo.
echo Success. You may close this window.
pause
exit /b 0
:FAIL
echo.
echo FAILED. Review the error above.
echo This launcher only bypasses the execution policy for this process.
echo No permanent execution-policy setting is changed.
pause
exit /b 1
