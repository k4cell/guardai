# 🧪 Laboratório GuardAI — SQL Injection no login (ataque e defesa)

Demonstração prática, em **Python + SQLite**, de como uma consulta SQL mal construída deixa a autenticação ser furada — e de como corrigir em uma linha. Tudo roda só na sua máquina, contra um banco de teste descartável.

> ⚠️ **Ético e legal:** o banco e os usuários são fictícios, criados só para o laboratório. Testar isso contra sistema de terceiros sem autorização é crime no Brasil (**Lei nº 12.737/2012**). Material educacional e defensivo.

## Arquivos

| Arquivo | Papel |
|---------|-------|
| `criar_banco.py` | cria o `guardai.db` com usuários de teste |
| `app_vulneravel.py` | login que **concatena** a entrada na SQL → vulnerável |
| `app_seguro.py` | mesmo login com **query parametrizada** → protegido |

## Como rodar

Precisa só de Python 3 (o `sqlite3` já vem com ele, sem `pip install`).

```powershell
python criar_banco.py
python app_vulneravel.py
python app_seguro.py
```

## O que acontece

### 1. O ataque (`app_vulneravel.py`)
A query é montada assim:

```python
query = f"SELECT ... WHERE usuario = '{usuario}' AND senha = '{senha}'"
```

Passando no campo usuário o payload:

```
admin' OR '1'='1' --
```

a SQL que chega ao banco vira:

```sql
SELECT usuario, papel FROM usuarios WHERE usuario = 'admin' OR '1'='1' --' AND senha = 'qualquer coisa'
```

- A aspa fecha o nome de usuário.
- `OR '1'='1'` torna a condição **sempre verdadeira**.
- `--` comenta o resto (incluindo a checagem de senha).

Resultado: **acesso liberado como administrador sem saber a senha**.

### 2. A defesa (`app_seguro.py`)
A única mudança que importa:

```python
cur.execute("SELECT ... WHERE usuario = ? AND senha = ?", (usuario, senha))
```

Com os `?`, o driver trata a entrada **como dado, nunca como código SQL**. O mesmo payload vira a busca por um usuário literalmente chamado `admin' OR '1'='1' --`, que não existe → **acesso negado**.

## Saída real do laboratório

```
=== ATAQUE: SQL Injection (sem saber a senha) ===
  SELECT usuario, papel FROM usuarios WHERE usuario = 'admin' OR '1'='1' --' AND senha = 'qualquer coisa'
[ACESSO LIBERADO] Entrou como 'admin' (papel: administrador)   <- app_vulneravel.py

=== Mesmo ataque de antes, agora bloqueado ===
[ACESSO NEGADO] usuario ou senha invalidos                      <- app_seguro.py
```

## Como se proteger (resumo)

- **Consultas parametrizadas** sempre. Nunca concatene entrada do usuário em SQL.
- **Senha com hash** (bcrypt/argon2), nunca em texto puro como neste lab didático.
- **Menor privilégio** no banco: a aplicação não precisa de usuário dono de tudo.
- **Validação de entrada** e mensagens de erro genéricas (não revele a estrutura da query).
