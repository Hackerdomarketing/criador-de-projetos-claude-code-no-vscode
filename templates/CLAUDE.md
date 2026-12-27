# [NOME DO PROJETO] — instruções para o Claude Code

@AGENTS.md
@ARQUITETURA-MENTAL.md

O `AGENTS.md` traz o que vale para qualquer agente de programação (comandos, organização, armadilhas).
Este arquivo traz só o que é específico do Claude Code.

## Backlog do projeto

Ao iniciar a sessão, leia o `BACKLOG.md` da raiz e liste ao dono **apenas os títulos** dos itens
pendentes. Depois pare: só informe, sem perguntar se deve começar e sem sugerir por onde começar. Se as
três seções estiverem vazias, não diga nada.

- **Nunca** escreva no `BACKLOG.md` sem autorização explícita do dono.
- **Nunca** execute um item dele por iniciativa própria.
- Toda anotação tem os **5 campos obrigatórios**: o quê, por quê/importância, como deve ser feito,
  detalhes importantes e onde no código. Se faltar informação, pergunte ao dono e explique por que
  aquela resposta importa. Regras completas em `.claude/rules/backlog.md`.

## Gatilhos automáticos ativos

- **Antes de comandos Git** (gatilho do projeto `.claude/hooks/bloquear-envio-de-segredos.py`): barra o
  envio de `.env`, chaves e arquivos sigilosos.

## Quando acrescentar algo a este arquivo

Só o que a IA não descobre lendo o código. Se ela errar a mesma coisa duas vezes, acrescente uma linha
em "Armadilhas" no `AGENTS.md`. Se uma regra não pode ter exceção, ela vira gatilho, e não texto.

---

Projeto criado em [DATA-ATUAL].
