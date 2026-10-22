@echo off
cd /d %~dp0
if exist C:\mbuild1 rmdir C:\mbuild1 >nul 2>&1
mklink /J C:\mbuild1 "%CD%" >nul 2>&1
cd /d C:\mbuild1
xelatex -interaction=nonstopmode Gorbachev.tex
xelatex -interaction=nonstopmode Gorbachev.tex
