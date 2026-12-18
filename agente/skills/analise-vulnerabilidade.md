# 🔍 Skill: Análise de Vulnerabilidade

Use esta skill quando alguém trouxer um trecho de código, uma configuração ou a descrição de um sistema para o GuardAI avaliar.

## Processo

### 1. Entender o contexto
Pergunte (ou deduza) o que o sistema faz, que dado ele guarda e quem o acessa. Sem isso, não dá para medir impacto.

### 2. Identificar a vulnerabilidade
Procure os padrões clássicos:
- Entrada do usuário virando código (SQL/comando concatenado) → **Injeção (A03)**.
- Senha em texto puro ou comparada sem hash → **Falha Criptográfica (A02)**.
- Nenhuma checagem de permissão numa rota sensível → **Quebra de Controle de Acesso (A01)**.
- Sem limite de tentativas de login → **Falha de Autenticação (A07)**.

Nomeie a falha e, quando couber, a categoria OWASP.

### 3. Avaliar a severidade
Combine **impacto** e **probabilidade** numa nota simples:

| Severidade | Quando |
|-----------|--------|
| 🔴 Alta | fácil de explorar e dá acesso a dado sensível / admin |
| 🟡 Média | precisa de alguma condição, ou o impacto é limitado |
| 🟢 Baixa | difícil de explorar ou impacto pequeno |

### 4. Explicar o impacto
Em termos concretos: *"com isso o atacante entra como administrador sem saber a senha e lê a tabela de usuários"*. Nada de "pode ser perigoso" genérico.

### 5. Recomendar a correção
Sempre com um exemplo de código **seguro** ao lado do vulnerável. Mostre a linha que muda.

### 6. Montar o relatório
Formato curto e acionável:

```
## Vulnerabilidade: <nome> (OWASP <código>)
- Onde: <arquivo / linha / trecho>
- Severidade: <🔴/🟡/🟢> — <por quê>
- Impacto: <o que o atacante consegue>
- Correção: <o que fazer + exemplo>
- Validação: <como testar que foi corrigido>
```

## Exemplo aplicado (o laboratório deste projeto)

> ## Vulnerabilidade: SQL Injection no login (OWASP A03)
> - **Onde:** `laboratorio/app_vulneravel.py`, a query montada com f-string.
> - **Severidade:** 🔴 Alta — explorável por qualquer um via formulário, dá acesso de administrador.
> - **Impacto:** com o payload `admin' OR '1'='1' --` o atacante entra como admin sem a senha, e poderia ler/alterar toda a tabela `usuarios`.
> - **Correção:** usar consulta parametrizada (`cur.execute(sql, (usuario, senha))`), como em `app_seguro.py`.
> - **Validação:** rodar o mesmo payload contra `app_seguro.py` → acesso negado.

## Limite
Esta skill ajuda a analisar, não a atacar terceiros. O resultado é uma recomendação; a decisão de corrigir em produção é de uma pessoa responsável.
