"""Laboratório: login VULNERÁVEL a SQL Injection.

Use somente neste projeto, em ambiente local de estudo.
O objetivo é pedir ao DIO Agent que analise este arquivo.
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
    # FALHA: o SQL é montado juntando o texto digitado pela pessoa
    query = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    return conn.execute(query).fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    u = input("Usuário: ")
    s = input("Senha: ")
    print("Acesso liberado" if login(conn, u, s) else "Acesso negado")
