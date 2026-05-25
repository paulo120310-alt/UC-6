import sqlite3

conexao = sqlite3.connect('meu_banco.db')
cursor = conexao.cursor()

comando_ddl = """
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    data_cadastro DATE
);
"""
cursor.execute(comando_ddl)

novos_clientes = [
    ('Carlos Souza', 'carlos@email.com', '2026-05-25'),
    ('Beatriz Santos', 'beatriz@email.com', '2026-05-25'),
    ('Marcos Oliveira', 'marcos@email.com', '2026-05-25'),
    ('Julia Costa', 'julia@email.com', '2026-05-25'),
    ('Paulo Enrick', 'Paulo@email.com', '2026-05-25'),
    ('Mayron', 'Mayron@email.com', '2026-05-25')
]

comando_dml = "INSERT INTO clientes (nome, email, data_cadastro) VALUES (?, ?, ?)"

cursor.executemany(comando_dml, novos_clientes)

conexao.commit()
print(f"{cursor.rowcount} registros inseridos com sucesso!")

cursor.close()
conexao.close()
print("Conexão com o banco de dados encerrada de forma segura.")