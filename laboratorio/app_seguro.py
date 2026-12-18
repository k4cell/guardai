"""
GuardAI - Laboratorio: login CORRIGIDO (defesa contra SQL Injection).

A diferenca para o app_vulneravel.py esta em uma linha: a consulta usa
parametros (os '?') em vez de concatenar texto. Assim o banco trata a
entrada do usuario SEMPRE como dado, nunca como codigo SQL.
"""
import os
import sqlite3

DB = os.path.join(os.path.dirname(__file__), "guardai.db")


def login(usuario, senha):
    con = sqlite3.connect(DB)
    cur = con.cursor()

    # >>> A DEFESA: query parametrizada. O '?' e um espaco para dado,
    #     e o driver escapa a entrada por conta propria.
    cur.execute(
        "SELECT usuario, papel FROM usuarios WHERE usuario = ? AND senha = ?",
        (usuario, senha),
    )
    linha = cur.fetchone()
    con.close()

    if linha:
        print(f"[ACESSO LIBERADO] Entrou como '{linha[0]}' (papel: {linha[1]})")
        return True
    print("[ACESSO NEGADO] usuario ou senha invalidos")
    return False


if __name__ == "__main__":
    print("=== Login legitimo (senha certa) ===")
    login("admin", "S3nh@Forte!2026")

    print("\n=== Mesmo ataque de antes, agora bloqueado ===")
    # Aqui o payload inteiro e tratado como um nome de usuario literal,
    # que simplesmente nao existe. O ataque falha.
    login("admin' OR '1'='1' --", "qualquer coisa")
