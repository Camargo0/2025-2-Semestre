# Sistema Antidoping CBF - Aplicação Distribuída

Sistema simples para cadastro e acompanhamento antidoping de atletas da Confederação Brasileira de Futebol.

## Estrutura do Projeto

```
Trabalho/
├── backend/
│   ├── app.py              # Aplicação Flask principal
│   ├── models.py           # Modelos de dados
│   ├── database.py         # Configuração do banco de dados
│   └── requirements.txt    # Dependências Python
├── frontend/
│   ├── index.html          # Página principal
│   ├── style.css           # Estilos
│   └── script.js           # Lógica JavaScript
└── README.md               # Este arquivo
```

## Funcionalidades

- ✅ Cadastro de atletas
- ✅ Registro de testes antidoping
- ✅ Consulta de atletas e testes
- ✅ Emissão de relatórios básicos
- ✅ API REST para integração

## Instalação e Execução

### Backend

```bash
cd backend
pip install -r requirements.txt
python app.py
```

O servidor estará rodando em `http://localhost:5000`

### Frontend

Abra o arquivo `frontend/index.html` no navegador ou use um servidor local:

```bash
cd frontend
python -m http.server 8000
```

Acesse `http://localhost:8000`

## API Endpoints

- `GET /api/atletas` - Lista todos os atletas
- `POST /api/atletas` - Cadastra novo atleta
- `GET /api/atletas/<id>` - Busca atleta por ID
- `GET /api/testes` - Lista todos os testes
- `POST /api/testes` - Registra novo teste antidoping
- `GET /api/relatorios` - Gera relatório básico

## Tecnologias

- **Backend**: Python 3, Flask, SQLite
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Banco de Dados**: SQLite (pode ser migrado para PostgreSQL)

## Arquitetura Distribuída

Esta aplicação foi projetada para ser facilmente escalável:

1. **API REST**: Permite múltiplos clientes e integrações
2. **Banco de Dados**: Pode ser replicado para alta disponibilidade
3. **Stateless**: Servidor sem estado facilita balanceamento de carga
4. **Microserviços**: Estrutura permite separação de serviços no futuro

## Próximos Passos

- Implementar autenticação e autorização
- Adicionar cache (Redis)
- Configurar balanceador de carga
- Implementar replicação de banco de dados
- Adicionar monitoramento e logs

