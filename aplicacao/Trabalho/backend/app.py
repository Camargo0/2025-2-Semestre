from flask import Flask, request, jsonify
from flask_cors import CORS
from database import init_db
from models import Atleta, TesteAntidoping
import json_db

app = Flask(__name__)
CORS(app)  # Permite requisições do frontend

# Inicializa os bancos de dados
init_db()  # SQLite
json_db.init_json_db()  # JSON

# ========== ROTAS DE ATLETAS ==========

@app.route('/api/atletas', methods=['GET'])
def listar_atletas():
    """Lista todos os atletas cadastrados"""
    try:
        atletas = Atleta.listar_todos()
        return jsonify({'success': True, 'data': atletas}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/atletas', methods=['POST'])
def criar_atleta():
    """Cadastra um novo atleta"""
    try:
        data = request.get_json()
        
        # Validação básica
        if not data.get('nome') or not data.get('cpf') or not data.get('data_nascimento'):
            return jsonify({'success': False, 'error': 'Campos obrigatórios: nome, cpf, data_nascimento'}), 400
        
        # Remove formatação do CPF (mantém apenas números)
        import re
        cpf_limpo = re.sub(r'\D', '', str(data['cpf']))
        
        # Valida se o CPF tem 11 dígitos
        if len(cpf_limpo) != 11:
            return jsonify({'success': False, 'error': 'CPF deve conter 11 dígitos'}), 400
        
        atleta = Atleta.criar(
            nome=data['nome'],
            cpf=cpf_limpo,  # Armazena apenas números
            data_nascimento=data['data_nascimento'],
            clube=data.get('clube'),
            federacao=data.get('federacao'),
            posicao=data.get('posicao')
        )
        
        if atleta:
            # Também salva no JSON
            atleta_json = {
                'id': atleta['id'],
                'nome': atleta['nome'],
                'cpf': atleta['cpf'],
                'data_nascimento': atleta['data_nascimento'],
                'clube': atleta.get('clube'),
                'federacao': atleta.get('federacao'),
                'posicao': atleta.get('posicao')
            }
            json_db.adicionar_atleta(atleta_json)
            
            return jsonify({'success': True, 'data': atleta}), 201
        else:
            return jsonify({'success': False, 'error': 'CPF já cadastrado'}), 400
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/atletas/<int:atleta_id>', methods=['GET'])
def buscar_atleta(atleta_id):
    """Busca um atleta por ID"""
    try:
        atleta = Atleta.buscar_por_id(atleta_id)
        if atleta:
            # Busca também os testes do atleta
            testes = TesteAntidoping.buscar_por_atleta(atleta_id)
            atleta['testes'] = testes
            return jsonify({'success': True, 'data': atleta}), 200
        else:
            return jsonify({'success': False, 'error': 'Atleta não encontrado'}), 404
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ========== ROTAS DE TESTES ANTIDOPING ==========

@app.route('/api/testes', methods=['GET'])
def listar_testes():
    """Lista todos os testes antidoping"""
    try:
        testes = TesteAntidoping.listar_todos()
        return jsonify({'success': True, 'data': testes}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/testes', methods=['POST'])
def criar_teste():
    """Registra um novo teste antidoping"""
    try:
        data = request.get_json()
        
        # Validação básica
        if not data.get('atleta_id') or not data.get('data_teste') or not data.get('tipo_teste') or not data.get('resultado'):
            return jsonify({'success': False, 'error': 'Campos obrigatórios: atleta_id, data_teste, tipo_teste, resultado'}), 400
        
        # Verifica se o atleta existe
        atleta = Atleta.buscar_por_id(data['atleta_id'])
        if not atleta:
            return jsonify({'success': False, 'error': 'Atleta não encontrado'}), 404
        
        teste = TesteAntidoping.criar(
            atleta_id=data['atleta_id'],
            data_teste=data['data_teste'],
            tipo_teste=data['tipo_teste'],
            resultado=data['resultado'],
            laboratorio=data.get('laboratorio'),
            observacoes=data.get('observacoes')
        )
        
        # Também salva no JSON
        if teste:
            teste_json = {
                'id': teste['id'],
                'atleta_id': teste['atleta_id'],
                'data_teste': teste['data_teste'],
                'tipo_teste': teste['tipo_teste'],
                'resultado': teste['resultado'],
                'laboratorio': teste.get('laboratorio'),
                'observacoes': teste.get('observacoes')
            }
            json_db.adicionar_teste(teste_json)
        
        return jsonify({'success': True, 'data': teste}), 201
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ========== ROTAS DE RELATÓRIOS ==========

@app.route('/api/relatorios', methods=['GET'])
def gerar_relatorio():
    """Gera relatório básico do sistema"""
    try:
        atletas = Atleta.listar_todos()
        testes = TesteAntidoping.listar_todos()
        
        # Estatísticas básicas
        total_atletas = len(atletas)
        total_testes = len(testes)
        
        # Contagem por resultado
        resultados = {}
        for teste in testes:
            resultado = teste['resultado']
            resultados[resultado] = resultados.get(resultado, 0) + 1
        
        relatorio = {
            'total_atletas': total_atletas,
            'total_testes': total_testes,
            'testes_por_resultado': resultados,
            'atletas': atletas,
            'testes': testes
        }
        
        return jsonify({'success': True, 'data': relatorio}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ========== ROTA DE SAÚDE ==========

@app.route('/api/health', methods=['GET'])
def health_check():
    """Verifica se a API está funcionando"""
    return jsonify({'status': 'ok', 'message': 'API funcionando corretamente'}), 200

# ========== ROTAS DE BACKUP JSON ==========

@app.route('/api/backup/exportar', methods=['GET'])
def exportar_backup():
    """Exporta todos os dados em formato JSON"""
    try:
        dados = json_db.exportar_dados()
        return jsonify({'success': True, 'data': dados}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/backup/importar', methods=['POST'])
def importar_backup():
    """Importa dados de um arquivo JSON"""
    try:
        data = request.get_json()
        if json_db.importar_dados(data):
            return jsonify({'success': True, 'message': 'Dados importados com sucesso'}), 200
        else:
            return jsonify({'success': False, 'error': 'Formato de dados inválido'}), 400
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/backup/visualizar', methods=['GET'])
def visualizar_json():
    """Visualiza o conteúdo do arquivo JSON"""
    try:
        dados = json_db.carregar_json()
        return jsonify({'success': True, 'data': dados}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    print("🚀 Servidor iniciando em http://localhost:5000")
    print("📊 API disponível em http://localhost:5000/api")
    print("💾 Backup JSON: dados_antidoping.json")
    app.run(debug=True, host='0.0.0.0', port=5000)

