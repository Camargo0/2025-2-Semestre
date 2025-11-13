import sqlite3
from datetime import datetime

def init_db():
    """Inicializa o banco de dados com as tabelas necessárias"""
    conn = sqlite3.connect('antidoping.db')
    cursor = conn.cursor()
    
    # Tabela de atletas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS atletas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cpf TEXT UNIQUE NOT NULL,
            data_nascimento TEXT NOT NULL,
            clube TEXT,
            federacao TEXT,
            posicao TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Tabela de testes antidoping
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS testes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            atleta_id INTEGER NOT NULL,
            data_teste TEXT NOT NULL,
            tipo_teste TEXT NOT NULL,
            laboratorio TEXT,
            resultado TEXT NOT NULL,
            observacoes TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (atleta_id) REFERENCES atletas(id)
        )
    ''')
    
    conn.commit()
    conn.close()

def get_db():
    """Retorna conexão com o banco de dados"""
    conn = sqlite3.connect('antidoping.db')
    conn.row_factory = sqlite3.Row
    return conn

