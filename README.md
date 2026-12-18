# 🛡️ GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

**Projeto Final** do Bootcamp **Santander — Cibersegurança do Zero à Prática** (DIO).

O GuardAI é um **agente de IA** especializado em segurança da informação, acompanhado de um **laboratório prático** que prova, na mão, uma das vulnerabilidades mais clássicas da web: o **SQL Injection** no login. O projeto mostra o **ataque** e a **defesa**, amarrando o que foi visto no bootcamp (Linux, pentest, brute force, malware) numa ferramenta que analisa e ensina a corrigir falhas.

> ⚠️ **Aviso ético e legal:** todo o laboratório roda na minha máquina, contra um banco de teste descartável, sem dado real e sem alvo de terceiros. Explorar sistemas sem autorização é crime no Brasil (**Lei nº 12.737/2012**). Material exclusivamente educacional e defensivo.

---

## 🗂️ Estrutura

```
desafio-guardai/
├── agente/
│   ├── GUARDAI.md                      # definição do agente (persona, base, skill)
│   ├── conhecimento/
│   │   └── fundamentos-seguranca.md    # CIA, vulnerabilidade x ameaça x risco, OWASP
│   └── skills/
│       └── analise-vulnerabilidade.md  # processo de análise: identificar, severidade, correção
└── laboratorio/
    ├── criar_banco.py                  # cria o SQLite de teste
    ├── app_vulneravel.py               # login vulnerável a SQL Injection
    ├── app_seguro.py                   # login corrigido (query parametrizada)
    └── README.md                       # roteiro do lab, passo a passo
```

---

## 🤖 Parte 1 — O agente GuardAI

Um agente definido em Markdown, no mesmo modelo do DIO Agent: um arquivo de **persona** aponta para uma **base de conhecimento** (fundamentos de segurança) e uma **skill** (análise de vulnerabilidade). Dado um código ou sistema, ele identifica a falha, classifica pela OWASP, avalia a severidade (impacto × probabilidade), explica o impacto e recomenda a correção, organizando tudo num relatório curto.

👉 Detalhes em [`agente/GUARDAI.md`](agente/GUARDAI.md).

**Tecnologias:** Markdown, estrutura de agente (persona + conhecimento + skill), Git/GitHub.

---

## 🧪 Parte 2 — O laboratório (SQL Injection)

Para não ficar só na teoria, o agente foi colocado à prova contra uma falha real, feita em **Python + SQLite**:

- `app_vulneravel.py` monta a query concatenando a entrada do usuário. Com o payload `admin' OR '1'='1' --` o login é furado e o acesso sai como **administrador, sem senha**.
- `app_seguro.py` troca a concatenação por **consulta parametrizada**. O mesmo ataque passa a ser tratado como dado literal e é **bloqueado**.

👉 Passo a passo e a saída real em [`laboratorio/README.md`](laboratorio/README.md).

**Tecnologias:** Python 3, SQLite (`sqlite3`, já incluso no Python).

### Rodar

```powershell
cd laboratorio
python criar_banco.py
python app_vulneravel.py
python app_seguro.py
```

---

## 🧠 O que este projeto demonstra

| Item | Onde aparece |
|------|--------------|
| Tríade CIA e OWASP A03 (Injeção) | base de conhecimento + lab |
| Diferença vulnerabilidade × ameaça × risco | `fundamentos-seguranca.md` |
| Processo de análise de vulnerabilidade | `analise-vulnerabilidade.md` |
| Ataque **e** defesa, com código | laboratório |
| Postura ética e base legal | este README |

---

## 🔗 Projetos irmãos do bootcamp

- [Força bruta com Medusa e Kali](../desafio-medusa-bruteforce/) — ataque a autenticação (A07).
- [Malware em Python (ransomware + keylogger)](../desafio-malware-python/) — malware e defesa.
