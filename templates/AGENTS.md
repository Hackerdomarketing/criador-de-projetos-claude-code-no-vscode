# [NOME DO PROJETO]

[Uma frase: o que o projeto faz e para quem.]

## Comandos

<!-- Preencher com os comandos reais do projeto. Apagar as linhas que não existirem. -->

- Instalar as dependências: `[comando]`
- Rodar o projeto: `[comando]`
- Rodar os testes: `[comando]`
- Conferir antes de entregar: `[comando de verificação, ex.: lint + typecheck + testes]`

## Como o código é organizado

- Uma pasta por funcionalidade dentro de `src/`, com nome descritivo (`src/pagamentos/`). Em Python, com
  sublinhado (`src/cadastro_de_clientes/`); em JavaScript e TypeScript, com hífen
  (`src/cadastro-de-clientes/`). Nada de pastas genéricas como `utils/`, `helpers/` ou `misc/`.
- O teste segue o costume da linguagem: em JavaScript e TypeScript, ao lado do arquivo testado; em
  Python, na pasta `tests/`.
- Pastas que só nascem quando precisarem:
  - `tests/` → quando surgir o primeiro teste (se a linguagem usar pasta separada)
  - `docs/decisoes/` → quando surgir uma decisão que o código sozinho não explica
  - `docs/planos/` → quando uma tarefa passar de uma sessão ou envolver mais de um agente

## Armadilhas

<!-- Acrescentar aqui quando um agente errar a mesma coisa duas vezes. Uma linha por armadilha. -->

- [nenhuma registrada ainda]

## Segurança

- Nunca versionar `.env`, `.env.*` (exceto `.env.example`), `credentials.json`, `*.pem` ou `*.key`.
- O `.env.example` tem apenas os nomes das variáveis, sem os valores reais.

## Antes de perguntar ao dono

1. Deduza pelo contexto da conversa e pela estrutura do projeto.
2. Procure com as ferramentas disponíveis (arquivos, busca).
3. Confira a documentação oficial se a resposta depender de tecnologia que pode ter mudado no último ano.
4. No máximo 2 tentativas iguais por problema; depois mude de rota. Cada rota materialmente diferente
   conta como uma das **7 rotas** antes de desistir.

Só pare e relate a lacuna depois de 7 rotas, ou antes apenas em bloqueio humano (senha, código, CAPTCHA)
ou risco de dano.

<!-- SÓ SE O PROJETO USAR TIME DE AGENTES: manter o bloco abaixo. Senão, apagar. -->
## Time de agentes

- Cada papel tem um arquivo em `.claude/agents/<papel>.md`.
- Cada agente trabalha na sua própria cópia paralela do projeto (worktree, em `.claude/worktrees/`). O
  arquivo `.worktreeinclude` leva o `.env` para cada cópia.
- **Um dono por pasta:** cada agente só edita as pastas que são dele (por funcionalidade ou por camada).
  Dois agentes no mesmo arquivo causam sobrescrita. Quem só revisa não edita: aponta, e o dono corrige.
  Arquivos da raiz têm um dono só: a conversa principal. A divisão está em `docs/planos/divisao-de-donos.md`.
- Os agentes devolvem relatório; a conversa principal junta os resultados.
- O plano fica em `docs/planos/`, e os testes servem de juiz da entrega.
<!-- FIM DO BLOCO TIME DE AGENTES -->
