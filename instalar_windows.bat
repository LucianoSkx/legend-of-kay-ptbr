@echo off
setlocal
cd /d "%~dp0"
title Traducao PT-BR - Legend of Kay Anniversary

py -3 --version >nul 2>nul
if %errorlevel%==0 goto com_py

python --version >nul 2>nul
if %errorlevel%==0 goto com_python

echo.
echo Python nao encontrado neste PC.
echo Instale o Python 3 em: https://www.python.org/downloads/
echo Durante a instalacao, marque "Add python.exe to PATH".
echo Depois clique duas vezes neste arquivo de novo.
echo.
pause
exit /b 1

:com_py
py -3 instalar.py %*
goto fim

:com_python
python instalar.py %*

:fim
echo.
pause
