@echo off
title Sistema de Gerenciamento de Barbearia
cd /d "%~dp0"
py src\main.py
if errorlevel 1 (
    echo.
    echo Nao foi possivel iniciar o sistema.
    echo Verifique se o Python esta instalado.
    pause
)
