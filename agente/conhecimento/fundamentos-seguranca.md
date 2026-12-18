# 📚 Fundamentos de Segurança da Informação

Base de conhecimento do GuardAI. Conteúdo revisado durante o Bootcamp Santander — Cibersegurança do Zero à Prática (DIO).

## A tríade CIA

Os três pilares que toda medida de segurança tenta proteger:

- **Confidencialidade (Confidentiality):** só quem tem permissão acessa a informação. Quebra típica: vazamento de dados, SQL Injection que lê a tabela de usuários.
- **Integridade (Integrity):** a informação não é alterada sem autorização. Quebra típica: adulteração de registros, um ataque que troca o papel de um usuário para "administrador".
- **Disponibilidade (Availability):** quem precisa consegue acessar quando precisa. Quebra típica: ataque de negação de serviço (DoS), ransomware que criptografa os arquivos.

## Vulnerabilidade × Ameaça × Risco

Três palavras que parecem sinônimos mas não são:

- **Vulnerabilidade:** a fraqueza em si (ex.: um login que monta SQL concatenando texto).
- **Ameaça:** o agente ou evento que pode explorar a fraqueza (ex.: um atacante na internet).
- **Risco:** a combinação dos dois — a chance de a ameaça explorar a vulnerabilidade **e** o impacto disso. `Risco ≈ probabilidade × impacto`.

Exemplo: a *vulnerabilidade* é o SQL concatenado; a *ameaça* é qualquer um que mande um formulário; o *risco* é alto porque é fácil de explorar e dá acesso de administrador.

## OWASP Top 10 (web) — os campeões

Lista das falhas mais comuns em aplicações web. As que mais aparecem em desafio:

- **A01 — Quebra de Controle de Acesso:** usuário acessa o que não devia.
- **A02 — Falhas Criptográficas:** senha em texto puro, HTTPS ausente.
- **A03 — Injeção:** SQL Injection, comandos de SO. **É o foco do laboratório deste projeto.**
- **A05 — Configuração Incorreta de Segurança:** serviço com senha padrão, porta exposta.
- **A07 — Falhas de Identificação e Autenticação:** senha fraca, sem bloqueio após N tentativas (é a porta que o brute force do desafio da Medusa usa).

## Boas práticas que resolvem a maioria dos casos

- **Nunca confie na entrada do usuário.** Valide e trate tudo que vem de fora como potencialmente hostil.
- **Consultas parametrizadas** (prepared statements) em vez de concatenar SQL.
- **Senhas com hash** (bcrypt/argon2), nunca em texto puro.
- **Menor privilégio:** cada conta/serviço só com o acesso que precisa.
- **Defesa em camadas:** uma falha não deve ser suficiente para comprometer tudo.
- **Logs e monitoramento:** registrar tentativas de login é o que permite detectar um brute force.

## Base legal (Brasil)

Acessar ou alterar sistema de terceiros sem autorização é crime — **Lei nº 12.737/2012** (Lei Carolina Dieckmann) e o **Marco Civil da Internet**. Todo teste deste projeto roda em ambiente próprio e isolado.
