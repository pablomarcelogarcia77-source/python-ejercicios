@echo off
cd /d "%~dp0"
echo Ejecutando contador de palabras...
echo.
py contador.py
if errorlevel 1 (
    echo.
    echo Intentando con python...
    python contador.py
)  contador_palabras\texto.txt

echo.
pause

