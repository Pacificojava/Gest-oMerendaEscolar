@echo off
REM Iniciar o Sistema de Merenda Escolar

echo ========================================
echo Sistema de Gestão da Merenda Escolar
echo ========================================
echo.
echo Iniciando servidor...
echo.

cd /d "%~dp0"
python sistema_merenda_escolar_flask_python.py

pause
