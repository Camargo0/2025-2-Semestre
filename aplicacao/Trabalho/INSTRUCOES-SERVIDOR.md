# Como Iniciar o Servidor

## Opção 1: Script Automático (Recomendado)

**Windows:**
- Clique duas vezes em `iniciar.bat`
- OU execute: `.\iniciar-servidor.ps1` no PowerShell

## Opção 2: Manual

1. Abra o terminal/PowerShell
2. Navegue até a pasta do projeto:
   ```powershell
   cd backend
   ```

3. Instale as dependências (se ainda não instalou):
   ```powershell
   pip install -r requirements.txt
   ```

4. Inicie o servidor:
   ```powershell
   python app.py
   ```

## Verificar se está funcionando

Após iniciar, você verá:
```
🚀 Servidor iniciando em http://localhost:5000
📊 API disponível em http://localhost:5000/api
```

Acesse no navegador: http://localhost:5000/api/health

Se retornar `{"status": "ok"}`, o servidor está funcionando!

## Problemas Comuns

### Python não encontrado
- Instale Python: https://www.python.org/downloads/
- ⚠️ **IMPORTANTE**: Marque "Add Python to PATH" durante a instalação

### Porta 5000 já em uso
- Feche outros programas usando a porta 5000
- OU altere a porta no arquivo `backend/app.py` (última linha)

### Erro ao instalar dependências
```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

