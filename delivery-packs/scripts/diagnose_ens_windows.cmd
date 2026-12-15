@echo off
setlocal EnableExtensions DisableDelayedExpansion
title ENS Diagnostic - Windows
chcp 65001 >nul 2>&1
set "FILE=%~dp0diagnose_ens_windows.ps1"
echo =======================================================
echo ENS Ulm - checking Windows dependencies and connectivity
echo This check does NOT install apps or upload any files.
echo =======================================================
if not exist "%FILE%" (
 echo ERROR: diagnose_ens_windows.ps1 not found.
 echo Keep all extracted files in the same directory.
 goto ERROR
)
where powershell.exe >nul 2>&1
if errorlevel 1 (
 echo ERROR: Windows PowerShell is missing.
 goto ERROR
)
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%FILE%"
if errorlevel 1 goto ERROR
echo.
echo Finished. Diagnostic report should be open in Notepad.
pause
exit /b 0
:ERROR
echo.
echo Diagnostic launcher failed. Please take a screenshot of this window.
pause
exit /b 1
