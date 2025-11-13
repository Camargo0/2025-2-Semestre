@echo off
echo ========================================
echo   Sistema Antidoping CBF
echo ========================================
echo.

cd backend

echo Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo Python nao encontrado!
    echo.
    echo Por favor, instale o Python 3.8 ou superior:
    echo https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo Python encontrado!
echo.

echo Instalando dependencias...
pip install -r requirements.txt

echo.
echo Iniciando servidor...
echo Servidor rodando em: http://localhost:5000
echo Pressione Ctrl+C para parar o servidor
echo.

python app.py

