import sqlite3
from database import get_db

class Atleta:
    @staticmethod
    def criar(nome, cpf, data_nascimento, clube=None, federacao=None, posicao=None):
        """Cria um novo atleta"""
        conn = get_db()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO atletas (nome, cpf, data_nascimento, clube, federacao, posicao)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (nome, cpf, data_nascimento, clube, federacao, posicao))
            conn.commit()
            atleta_id = cursor.lastrowid
            return Atleta.buscar_por_id(atleta_id)
        except sqlite3.IntegrityError:
            return None
        finally:
            conn.close()
    
    @staticmethod
    def buscar_por_id(atleta_id):
        """Busca atleta por ID"""
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM atletas WHERE id = ?', (atleta_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    @staticmethod
    def listar_todos():
        """Lista todos os atletas"""
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM atletas ORDER BY nome')
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    @staticmethod
    def buscar_por_cpf(cpf):
        """Busca atleta por CPF"""
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM atletas WHERE cpf = ?', (cpf,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None

class TesteAntidoping:
    @staticmethod
    def criar(atleta_id, data_teste, tipo_teste, resultado, laboratorio=None, observacoes=None):
        """Registra um novo teste antidoping"""
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO testes (atleta_id, data_teste, tipo_teste, resultado, laboratorio, observacoes)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (atleta_id, data_teste, tipo_teste, resultado, laboratorio, observacoes))
        conn.commit()
        teste_id = cursor.lastrowid
        conn.close()
        return TesteAntidoping.buscar_por_id(teste_id)
    
    @staticmethod
    def buscar_por_id(teste_id):
        """Busca teste por ID"""
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM testes WHERE id = ?', (teste_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    @staticmethod
    def listar_todos():
        """Lista todos os testes"""
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT t.*, a.nome as atleta_nome, a.cpf as atleta_cpf
            FROM testes t
            JOIN atletas a ON t.atleta_id = a.id
            ORDER BY t.data_teste DESC
        ''')
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    @staticmethod
    def buscar_por_atleta(atleta_id):
        """Busca todos os testes de um atleta"""
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM testes WHERE atleta_id = ? ORDER BY data_teste DESC', (atleta_id,))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

