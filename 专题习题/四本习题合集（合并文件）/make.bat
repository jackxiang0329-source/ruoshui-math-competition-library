@echo off
cd /d %~dp0
xelatex -interaction=nonstopmode Compendium.tex
xelatex -interaction=nonstopmode Compendium.tex
