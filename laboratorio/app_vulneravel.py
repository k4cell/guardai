"""
GuardAI - Laboratorio: login VULNERAVEL a SQL Injection.

O erro esta em montar a consulta SQL concatenando o que o usuario digita
direto na string. Um atacante consegue "fechar" a aspa e injetar logica
SQL propria, furando a autenticacao sem saber a senha.

NAO use este padrao em codigo de verdade. E so para ver o ataque acontecer.
"""
import os
import sqlite3

DB = os.path.join(os.path.dirname(__file__), "guardai.db")


def login(usuario, senha):
    con = sqlite3.connect(DB)
    cur = con.cursor()

    # >>> A FALHA: a entrada do usuario vira parte do codigo SQL.
    query = (
        "SELECT usuario, papel FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    print(f"\n[SQL que foi enviada ao banco]\n  {query}")

    cur.execute(query)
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

    print("\n=== Tentativa honesta (senha errada) ===")
    login("admin", "chute")

    print("\n=== ATAQUE: SQL Injection (sem saber a senha) ===")
    # O payload fecha a aspa do usuario, injeta um OR sempre verdadeiro
    # e comenta o resto da query com --.
    login("admin' OR '1'='1' --", "qualquer coisa")
