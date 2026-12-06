import sqlite3

def conectar():
    conn = sqlite3.connect("gerando_falcoes.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS familias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cpf_nis TEXT UNIQUE NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS entregas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            familia_id INTEGER,
            mes_referencia TEXT NOT NULL,
            FOREIGN KEY(familia_id) REFERENCES familias(id)
        )
    """)
    conn.commit()
    return conn
    