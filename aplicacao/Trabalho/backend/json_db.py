import json
import os
from datetime import datetime

DB_FILE = 'dados_antidoping.json'

def init_json_db():
    """Inicializa o arquivo JSON se não existir"""
    if not os.path.exists(DB_FILE):
        dados_iniciais = {
            "atletas": [],
            "testes": [],
            "ultima_atualizacao": datetime.now().isoformat()
        }
        salvar_json(dados_iniciais)
        return dados_iniciais
    return carregar_json()

def carregar_json():
    """Carrega dados do arquivo JSON"""
    try:
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return init_json_db()
    except json.JSONDecodeError:
        # Se o arquivo estiver corrompido, cria um novo
        return init_json_db()

def salvar_json(dados):
    """Salva dados no arquivo JSON"""
    dados['ultima_atualizacao'] = datetime.now().isoformat()
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)

def adicionar_atleta(atleta):
    """Adiciona um atleta ao JSON"""
    dados = carregar_json()
    
    # Verifica se o CPF já existe
    for a in dados['atletas']:
        if a.get('cpf') == atleta.get('cpf'):
            return None
    
    # Gera ID se não existir
    if 'id' not in atleta or not atleta['id']:
        if dados['atletas']:
            atleta['id'] = max(a.get('id', 0) for a in dados['atletas']) + 1
        else:
            atleta['id'] = 1
    
    atleta['created_at'] = datetime.now().isoformat()
    dados['atletas'].append(atleta)
    salvar_json(dados)
    return atleta

def listar_atletas():
    """Lista todos os atletas"""
    dados = carregar_json()
    return dados.get('atletas', [])

def buscar_atleta_por_id(atleta_id):
    """Busca atleta por ID"""
    dados = carregar_json()
    for atleta in dados.get('atletas', []):
        if atleta.get('id') == atleta_id:
            return atleta
    return None

def adicionar_teste(teste):
    """Adiciona um teste ao JSON"""
    dados = carregar_json()
    
    # Verifica se o atleta existe
    atleta_existe = any(a.get('id') == teste.get('atleta_id') for a in dados['atletas'])
    if not atleta_existe:
        return None
    
    # Gera ID se não existir
    if 'id' not in teste or not teste['id']:
        if dados['testes']:
            teste['id'] = max(t.get('id', 0) for t in dados['testes']) + 1
        else:
            teste['id'] = 1
    
    teste['created_at'] = datetime.now().isoformat()
    dados['testes'].append(teste)
    salvar_json(dados)
    return teste

def listar_testes():
    """Lista todos os testes"""
    dados = carregar_json()
    testes = dados.get('testes', [])
    
    # Adiciona informações do atleta em cada teste
    atletas = {a['id']: a for a in dados.get('atletas', [])}
    for teste in testes:
        atleta_id = teste.get('atleta_id')
        if atleta_id in atletas:
            teste['atleta_nome'] = atletas[atleta_id].get('nome')
            teste['atleta_cpf'] = atletas[atleta_id].get('cpf')
    
    return testes

def buscar_testes_por_atleta(atleta_id):
    """Busca todos os testes de um atleta"""
    dados = carregar_json()
    return [t for t in dados.get('testes', []) if t.get('atleta_id') == atleta_id]

def exportar_dados():
    """Exporta todos os dados"""
    return carregar_json()

def importar_dados(dados_novos):
    """Importa dados (substitui tudo)"""
    if 'atletas' in dados_novos and 'testes' in dados_novos:
        salvar_json(dados_novos)
        return True
    return False

