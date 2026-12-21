"""Laboratório: login CORRIGIDO com consulta parametrizada.

Peça ao DIO Agent uma nova análise para confirmar a mitigação.
"""
import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)")
    cur.execute("INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'lab123')")
    conn.commit()
    return conn


def login(conn, usuario, senha):
    # Os valores vão separados do comando SQL: a entrada nunca vira código
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    return conn.execute(query, (usuario, senha)).fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    u = input("Usuário: ")
    s = input("Senha: ")
    print("Acesso liberado" if login(conn, u, s) else "Acesso negado")
