Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Iniciando Servidor CBF Antidoping" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Set-Location backend

# Tenta encontrar Python
$pythonCmd = $null
if (Get-Command python -ErrorAction SilentlyContinue) {
    $pythonCmd = "python"
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    $pythonCmd = "py"
} else {
    Write-Host "Python nao encontrado!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Por favor, instale o Python 3.8 ou superior:" -ForegroundColor Yellow
    Write-Host "https://www.python.org/downloads/" -ForegroundColor Blue
    Write-Host ""
    Write-Host "OU execute manualmente:" -ForegroundColor Yellow
    Write-Host "cd backend" -ForegroundColor White
    Write-Host "pip install -r requirements.txt" -ForegroundColor White
    Write-Host "python app.py" -ForegroundColor White
    Read-Host "Pressione Enter para sair"
    exit 1
}

Write-Host "Python encontrado!" -ForegroundColor Green
Write-Host ""

Write-Host "Instalando dependencias..." -ForegroundColor Yellow
& $pythonCmd -m pip install -r requirements.txt --quiet

Write-Host ""
Write-Host "Iniciando servidor..." -ForegroundColor Green
Write-Host "Servidor rodando em: http://localhost:5000" -ForegroundColor Cyan
Write-Host "Pressione Ctrl+C para parar o servidor" -ForegroundColor Yellow
Write-Host ""

& $pythonCmd app.py

