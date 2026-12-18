"""
GuardAI - Laboratorio: cria o banco SQLite de teste.
Roda uma vez antes dos outros scripts. Gera 'guardai.db' nesta pasta.
"""
import os
import sqlite3

DB = os.path.join(os.path.dirname(__file__), "guardai.db")


def criar():
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("DROP TABLE IF EXISTS usuarios")
    cur.execute(
        """
        CREATE TABLE usuarios (
            id     INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL,
            senha   TEXT NOT NULL,
            papel   TEXT NOT NULL
        )
        """
    )
    # Usuarios "cobaia" - so para o laboratorio, sem dado real.
    cur.executemany(
        "INSERT INTO usuarios (usuario, senha, papel) VALUES (?, ?, ?)",
        [
            ("admin", "S3nh@Forte!2026", "administrador"),
            ("cassiel", "estudando123", "usuario"),
        ],
    )
    con.commit()
    con.close()
    print(f"[OK] Banco criado em: {DB}")


if __name__ == "__main__":
    criar()
