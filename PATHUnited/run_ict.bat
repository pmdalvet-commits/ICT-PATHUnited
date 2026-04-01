@echo off
title PATHUnited Build System - ICT
cls
echo [ICT] A verificar ambiente Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Erro: Python nao encontrado no PATH do Windows.
    pause
    exit /b
)

echo [ICT] A iniciar Engine PATHUnited no Disco P...
cd /d %~dp0
python PATHUnited_Proj\main.py
pause