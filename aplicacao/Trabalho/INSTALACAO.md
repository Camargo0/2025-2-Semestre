# Guia de Instalação - Sistema Antidoping CBF

## Pré-requisitos

1. **Python 3.8 ou superior**
   - Download: https://www.python.org/downloads/
   - ⚠️ **IMPORTANTE**: Durante a instalação, marque a opção "Add Python to PATH"

## Instalação Rápida

### Windows

**Opção 1: Script Automático (Recomendado)**
1. Clique duas vezes em `iniciar.bat`
2. O script irá instalar as dependências e iniciar o servidor automaticamente

**Opção 2: Manual**
```powershell
cd backend
pip install -r requirements.txt
python app.py
```

### Linux/Mac

```bash
cd backend
pip3 install -r requirements.txt
python3 app.py
```

## Acessar a Aplicação

1. **Backend**: O servidor estará rodando em `http://localhost:5000`
2. **Frontend**: 
   - Abra o arquivo `frontend/index.html` no navegador
   - Ou use um servidor local:
     ```bash
     cd frontend
     python -m http.server 8000
     ```
     E acesse: `http://localhost:8000`

## Estrutura do Projeto

```
Trabalho/
├── backend/           # API REST (Flask)
│   ├── app.py        # Servidor principal
│   ├── models.py     # Modelos de dados
│   ├── database.py   # Configuração do banco
│   └── requirements.txt
├── frontend/         # Interface web
│   ├── index.html
│   ├── style.css
│   └── script.js
└── README.md
```

## Solução de Problemas

### Python não encontrado
- Verifique se o Python está instalado: `python --version`
- Certifique-se de que o Python foi adicionado ao PATH durante a instalação
- Tente usar `py` ao invés de `python` no Windows

### Erro ao instalar dependências
- Atualize o pip: `python -m pip install --upgrade pip`
- Use pip3 se tiver Python 2 e 3 instalados

### Porta 5000 já em uso
- Altere a porta no arquivo `backend/app.py` (última linha)
- Ou feche o programa que está usando a porta 5000

## Próximos Passos

Após a instalação, você pode:
1. Cadastrar atletas
2. Registrar testes antidoping
3. Consultar informações
4. Gerar relatórios

