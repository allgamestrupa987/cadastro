import sqlite3

# Criar conexão com o banco (vai criar o arquivo se não existir)
conn = sqlite3.connect('clientes.db')

# Criar tabela
conn.execute('''
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL,
    telefone TEXT
);
''')

print("Banco de dados e tabela criados com sucesso!")
conn.close()