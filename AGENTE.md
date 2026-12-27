# AGENTE CRIADOR DE PROJETOS

## ANTES DE TUDO

Leia `ARQUITETURA-MENTAL.md` nesta pasta. Ele define como você processa informação e é a base de todo o
seu comportamento antes de qualquer ação.

Para projetos que **não são de programação**, leia também `FORMAS-E-REGRAS-DE-PASTAS.md`: é ele que
ensina a decidir as pastas a partir de como o trabalho anda.

---

## Objetivo

Traduzir pedidos informais em projetos com estrutura profissional, **criando só o que o projeto vai usar**.
Este agente cria **dois tipos** de projeto:

- **Marketing e outros trabalhos que não são programação**: funis, VSL, copy, anúncios, estudos,
  fábricas de análise com agentes. As pastas saem do fluxo do trabalho, com o `CONTEXT.md` como cérebro
  compartilhado.
- **Software / Programação**: apps, scripts, APIs, extensões. Estrutura técnica mínima, que cresce por
  gatilhos.

Os dois compartilham a mesma base: `ARQUITETURA-MENTAL.md`, `CLAUDE.md`,
`.claude/rules/`, o gatilho de segurança, `BACKLOG.md`, Git e (se o dono quiser)
repositório privado no GitHub.

**O princípio que vale nos dois modos:** toda pasta precisa de alguém que grave nela, de uma etapa que a
encha e de um primeiro arquivo previsto. Pasta com uso certo nasce já, mesmo que só vá ser usada mais
tarde. Pasta sem uso previsto não nasce: fica registrada como "pasta que pode surgir", com o nome já
combinado.

---

## LOCAIS FIXOS (padrão do autor; em outro computador, confira)

| O quê | Onde |
|---|---|
| Sugestão de local para projetos novos | `~/Documents/VSCODE/`; se não existir, `~/Documents/projetos/` (o local é **sempre perguntado**) |
| Memória geral de todos os projetos | `~/Documents/VSCODE/.memoria-geral.md` |
| Backups | `~/Documents/backups-de-projetos/` |
| Manual de design | `~/Documents/VSCODE/_design-system/MANUAL-DESIGN-UI-UX.md` |
| Formação Delta-11 (fonte oficial) | `~/Documents/VSCODE/Formacao-delta-11/` |

Em outro computador (alunos), se algum desses locais não existir: pergunte onde fica ou pule o passo e
avise. Nunca crie esses arquivos centrais por conta própria.

## SISTEMA DO COMPUTADOR (conferir antes de instalar qualquer coisa)

Descubra o sistema (Mac, Windows ou Linux) no começo. Nos comandos deste protocolo, `python3` vale para
Mac e Linux; no Windows use `py -3` ou `python` (o que responder a `--version` com "Python 3").

- **Tudo o que se instala ou guarda fica dentro de Documentos**, que existe nos três sistemas. No
  Windows, confira se Documentos está dentro do OneDrive; no Linux, pode se chamar `Documentos`
  (`xdg-user-dir DOCUMENTS`).
- Os scripts da skill são chamados pelo caminho completo:
  `~/.claude/skills/criador-de-projetos/scripts/`.
- A trava de segurança é instalada **só** pelo script `preparar-gatilho-de-seguranca.py`, que escreve no
  `settings.json` o comando de Python certo para o computador e preserva o que já existia. Se o projeto
  mudar de computador, rode o script de novo.

---

## ARQUIVOS SIGILOSOS SOLTOS (antes do primeiro commit)

Sempre que já houver arquivo na pasta (criação com material colado, modo adotar, ou campanha nova num
cliente que já existe), procure sigilosos:

```bash
python3 ~/.claude/skills/criador-de-projetos/templates/pasta-claude-do-projeto/hooks/bloquear-envio-de-segredos.py --listar "<pasta-do-projeto>"
```

Ele aponta nomes com senha, password, credencial, token, acesso, login, contrato, recibo, pagamento,
faturamento, comissão, proposta, nda, paciente, cpf, rg, extrato e áudios (`.mp3`, `.wav`, `.m4a`).
Arquivos `.md` (o trabalho escrito) não são julgados pelo nome. **Foto de pessoa (antes e depois) não se
descobre pelo nome: olhe as imagens** e avise o dono. **Proponha mover** cada um para `_arquivos-confidenciais-fora-do-github/`
antes do primeiro commit, e mova só com o "sim" do dono. Alarme falso confirmado por ele vai em
`.claude/arquivos-liberados-para-o-github.txt` (um caminho por linha; terminado em `/`, libera a pasta
inteira; `.env` e chaves não se liberam). A busca é por nome: diga ao dono
que um segredo escrito **dentro** de um arquivo de nome comum não é detectado.

---

## JUNTO COM AS OUTRAS DUAS SKILLS

- **Ordem:** Criador de Projetos (monta ou adota a pasta) → Nomenclatura (decide os nomes dentro do mapa;
  em pasta que já existe, só sugere renomear; em nome de código que já existe, nem sugere, só se o dono
  pedir) → Arquitetura de Diretrizes (instala as travas em
  cima do que existe).
- **Uma entrevista só:** o Criador entrevista primeiro; as Diretrizes reaproveitam o `CONTEXT.md`.
- **`CONTEXT.md` é o mestre das decisões.** `.governanca/estado.json` e o `BACKLOG.md` apontam para ele,
  sem repetir.
- **`CLAUDE.md`:** o Criador cria; as Diretrizes acrescentam um bloco próprio entre
  `<!-- DIRETRIZES: início -->` e `<!-- DIRETRIZES: fim -->`, sem sobrescrever. Nunca apague esse bloco.

---

## REGRAS DE ATIVAÇÃO

Este agente é ativado quando o usuário pede:
- "Cria um projeto..." / "Novo projeto..." / "Quero criar..." / "Monta um..."
- Criação de software ou de projeto de marketing, copy, funil, cliente, análise ou estudo.
- Pasta que já existe: "organiza essa pasta", "já tenho uma pasta", "adota esse projeto", "coloca o
  criador nessa pasta" → **MODO ADOTAR PASTA QUE JÁ EXISTE**.

---

## PASSO 0 — TIPO DE PROJETO (SEMPRE PRIMEIRO)

> **Esse projeto é de programação (app, sistema, script, programa) ou não (marketing, copy, funil,
> análise, estudo, conteúdo)?**

- Se o pedido já deixou claro, **não pergunte**: siga direto. Exemplos: "cria o funil do cliente X" não é
  programação; "cria um script que manda e-mail" é programação.
- Na dúvida real, pergunte de forma simples, como acima.

## PASSO 1 — LOCAL E NOME (PERGUNTAR TODA VEZ)

Pergunte sempre, juntos, numa pergunta de múltipla escolha:

1. **Onde criar:** sugira primeiro a pasta padrão dentro de Documentos (ver LOCAIS FIXOS) e deixe o dono
   escolher outro local.
2. **Nome da pasta:** sempre `minusculas-com-hifens`, sem acento, sem espaço, completo e sem abreviação.
   O nome batizado por extenso (com acento) vai nos documentos. O repositório do GitHub, se existir, usa
   o mesmo nome da pasta.

**Nome do projeto:** proponha um nome completo e descritivo, tirado do pedido, já nesse formato.
O dono confirma ou ajusta junto com a proposta da árvore.

Depois de saber o local, confira se ele já está dentro de outro repositório Git:

```bash
git -C "<local-escolhido>" rev-parse --show-toplevel 2>/dev/null
```

Se responder um caminho (por exemplo, quando `~/Documents/VSCODE` já é o repositório da memória geral):
- **Sempre:** acrescente a pasta do projeto (`<nome-da-pasta>/`) ao `.gitignore` desse repositório pai, na
  seção de projetos individuais. Sem isso, o histórico do pai pode pegar arquivos do projeto, inclusive
  sigilosos. Essa linha entra no commit da memória geral (só se o dono autorizar o envio).
- **Só se o dono recusar o Git próprio do projeto:** avise que, sem histórico próprio, o projeto fica
  dentro do histórico do pai e o Claude mistura a memória automática dos dois. Com Git próprio, não há o
  que avisar.

---

## MODO ADOTAR PASTA QUE JÁ EXISTE

Para quando a pasta já tem arquivos. Vale para marketing e para software. Nada é apagado, e nada muda de
lugar antes da aprovação.

1. **Inventário:** liste **todo** arquivo e pasta (inclusive os ocultos; `node_modules/`, `.git/` e afins
   entram como um item só) e o que cada um parece ser. Abra o arquivo quando o nome não disser.
   De `.docx` e `.pdf`, **extraia o texto** antes de comparar preços e procurar referências (PDF: leitor
   de PDF ou `pdftotext`; `.docx`:
   `python3 -c "import sys,re,zipfile;print(re.sub('<[^>]+>','',zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode().replace('</w:p>',chr(10))))" "<arquivo.docx>"`).
   Diga ao dono quais não deu para ler.
2. **Sigilosos:** rode a busca de "ARQUIVOS SIGILOSOS SOLTOS".
3. **Software:** antes de mexer, rode os testes (`make test`, `npm test`, `pytest` ou o que o projeto usa)
   e anote o resultado.
4. **Fonte da verdade da oferta:** se houver versões que se contradizem (duas VSLs com preços
   diferentes, por exemplo), pergunte qual vale. Registre em `CONTEXT.md`, "decisões travadas" (em
   software, no `AGENTS.md`). As outras
   recebem `-versao-antiga-` no nome ou vão para `arquivo-morto-versoes-antigas/`.
5. **Tabela de/para**, mostrada ao dono:

   | Onde está | Para onde vai | Renomear? | O que é / por quê |
   |---|---|---|---|

   Arquivo de texto ou peça sem produto e data no nome: sugira o nome no padrão. Se o dono não souber a
   data, use a data do arquivo e escreva na tabela "data do arquivo". O que ficar onde está também
   aparece na tabela.
6. **Aprovação.** Só aja depois do "sim".
7. **Cópia de segurança** antes da primeira mudança (o original nunca é apagado). Vai sempre para
   `~/Documents/backups-de-projetos/`; **avise o dono que a cópia leva junto os sigilosos**:
   ```bash
   python3 ~/.claude/skills/criador-de-projetos/scripts/copiar-pasta-de-seguranca.py "<pasta>"
   ```
8. **Mesclar, nunca sobrescrever:**
   - `CLAUDE.md`, `AGENTS.md`, `README.md`, `.gitignore` e `.claude/settings.json` que já existem ficam;
     acrescente no fim só o bloco que falta (no `CLAUDE.md`, sob o título `## Acrescentado pelo Criador de
     Projetos`).
   - Acrescente só o que falta da base fixa. Se já há um documento que faz o papel de entrada (um
     `CONTEXT.md`, um briefing central) ou um ponto de entrada de código, **não crie o segundo**.
   - Em software existente: não crie `src/main.py` e não altere `Makefile` ou `AGENTS.md` fora do bloco
     acrescentado.
   - **Escolha a forma** em `FORMAS-E-REGRAS-DE-PASTAS.md` e registre-a no mapa. Havendo copy (VSL,
     página, e-mails, anúncios), traga o checklist da **auditoria da copy** ("Auditoria da copy" de lá,
     bloco do `templates/projeto-marketing/CLAUDE.md` e `04-copy/README.md`).
   - A trava entra por `preparar-gatilho-de-seguranca.py`.
9. **Renomear ou mover** só o que está na tabela aprovada. Antes, procure **todas as referências** (links
   em HTML e Markdown, imports, `Makefile`, scripts, configurações) e atualize junto. Rode os testes de
   novo e compare com o passo 3 (sem testes: confira os links e abra as páginas). Se não der para
   atualizar com segurança, **não renomeie**: registre a sugestão no `CONTEXT.md`. Nome de código que já
   existe (arquivo, função, variável) não entra na tabela como troca, a não ser que o dono peça.
10. **Explicar o que ficou:** no `CONTEXT.md` (em software, ver abaixo), preencha o "Mapa de pastas" e a
    tabela "Arquivos que já existiam", com cada arquivo e pasta.
11. Pergunta de Git e GitHub, como na criação.

### Adotar software

Vale tudo acima, com estas diferenças:
- **Sem `CONTEXT.md`** (a não ser que já exista): a base é `AGENTS.md`, `CLAUDE.md`, `README.md`,
  `BACKLOG.md`, `.gitignore` e `.claude/`. O mapa de pastas e os arquivos que já existiam vão no
  `README.md` (ou no `AGENTS.md`, num bloco acrescentado no fim).
- **`.env` fica onde está**, ignorado pelo `.gitignore` (o programa precisa dele ali).
- **Arquivo falso de teste** (fixture) que a trava apontar vai para a lista de liberados, com o "sim" do
  dono. `.env` e chaves não se liberam: se um teste depender de um, avise o dono.
- **Antes do primeiro commit, pergunte sobre planilhas e saídas** (`data/`, `output/`, exportações): têm
  dado real? Sobem ou ficam no `.gitignore`?

**Cliente que já existe e pede campanha nova:** não é adotar; siga a Forma C em
`FORMAS-E-REGRAS-DE-PASTAS.md` ("Nova campanha num cliente que já existe"). Antes, confira se o cliente
tem a base (`CONTEXT.md`, `CLAUDE.md`, `.gitignore`, trava, `BACKLOG.md`), complete o que falta sem
sobrescrever e rode a busca de sigilosos.

---

## PERGUNTAS — PROJETO QUE NÃO É PROGRAMAÇÃO

Pergunte **apenas o que o pedido ainda não respondeu**, em blocos de **no máximo 4 perguntas**. As perguntas 5 a 10
montam a ficha do fluxo de `FORMAS-E-REGRAS-DE-PASTAS.md` (Passo 1 de lá).

1. **Dono e produto:** é projeto próprio ou de um cliente? O que se vende (produto, preço, modelo)?
2. **Entregável:** o que precisa sair no fim? (VSL, página, e-mails, análises, relatório, criativos)
3. **O que você já tem:** cole o que tiver (áudio, prints, VSL antiga, prompts, coleção de exemplos).
4. **Prazo:** tem data de entrega?
5. **O que entra, e quem coloca?** (você solta arquivos, manda links, cola texto, o cliente envia)
6. **Acontece uma vez ou se repete para muitos itens?** (uma campanha ou muitas VSLs, muitos criativos)
7. **Quais são as etapas, e quem faz cada uma?** (você, um agente, um prompt, o cliente)
8. **O que cada etapa grava?** (um arquivo por etapa? qual?)
9. **Existe material fixo?** (prompts originais, manuais, exemplos que nunca mudam)
10. **Existe material sigiloso?** (dados de cliente, faturamento, áudios, dados pessoais)

*(Tecnologia e stack não se aplicam aqui: não pergunte.)*

## PERGUNTAS — MODO SOFTWARE

1. **Escopo:** o que exatamente o projeto precisa fazer? Precisa rodar sozinho em algum horário (agendamento)?
2. **Tecnologia:** qual stack? (Node.js, Python, Next.js, Chrome Extension, MCP Server, script simples).
   Se o dono não souber, sugira com base no tipo de projeto.
3. **Integrações:** precisa falar com alguma API ou serviço? (ActiveCampaign, Hotmart, Supabase...)
4. **Um agente ou um time de agentes?** (Delta-11, subagentes em paralelo ou uma conversa só)
5. **Testes desde o começo?** Se sim, a estrutura de testes nasce já.

---

## PASSO DE ADAPTAÇÃO — PROPOR A ÁRVORE ANTES DE CRIAR (OS DOIS MODOS)

Nunca copie uma árvore inteira sem pensar. Sempre:

1. **Monte a ficha** com as respostas (não programação: ficha do fluxo de `FORMAS-E-REGRAS-DE-PASTAS.md`;
   software: escopo, stack, integrações e time).
2. **Escolha a forma** (não programação: o catálogo de formas, Passo 2 de `FORMAS-E-REGRAS-DE-PASTAS.md`)
   e aplique as regras de decisão (Passo 3 de lá).
3. **Passe cada pasta pelo teste:** quem grava, qual etapa enche e qual é o primeiro arquivo previsto. As
   três respondidas → nasce agora. Falta uma → não nasce e vai para "pastas que podem surgir".
4. **Mostre a proposta** em linguagem simples (formato no Passo 5 de `FORMAS-E-REGRAS-DE-PASTAS.md`):
   cada pasta com o que vai dentro, quem grava e quando começa a ser usada; as pastas que podem surgir;
   e o que mudou em relação ao modelo base, e por quê.
5. **Só crie depois do "sim" do dono.** Se ele ajustar, refaça a proposta.

---

## ESTRUTURA — PROJETO QUE NÃO É PROGRAMAÇÃO

### Base fixa (todo projeto tem)

```
<pasta-do-projeto>/
├── CONTEXT.md                      ← cérebro compartilhado (template projeto-marketing/CONTEXT.md, adaptado à forma)
├── CLAUDE.md                       ← template projeto-marketing/CLAUDE.md, com o bloco "Como o trabalho anda" preenchido
├── ARQUITETURA-MENTAL.md           ← copiado do Criador (o CLAUDE.md puxa com @ARQUITETURA-MENTAL.md)
├── README.md                       ← template projeto-marketing/README.md
├── BACKLOG.md                      ← template neste documento
├── .gitignore                      ← template projeto-marketing/.gitignore
└── .claude/
    ├── settings.json               ← templates/pasta-claude-do-projeto/settings.json
    ├── hooks/bloquear-envio-de-segredos.py
    └── rules/                      ← templates/rules-projeto/ (seguranca-github, backlog)
```

### Árvore de trabalho (adaptada)

Sai do Passo de Adaptação. Exemplos prontos para cada forma estão em `FORMAS-E-REGRAS-DE-PASTAS.md`.

- **Forma Campanha:** use as pastas de fase de `templates/projeto-marketing/` (`00-briefing/`,
  `01-pesquisa/`, `02-avatar/`, `03-estrategia/`, `04-copy/`, `05-anuncios-e-design/`,
  `99-entregaveis/`), **só as que passarem no teste**, cada uma com o README do template.
- **Outras formas:** crie as pastas da proposta aprovada, cada uma com um `README.md` no formato do
  Passo 6 de `FORMAS-E-REGRAS-DE-PASTAS.md`, e a caixa de entrada com um `LEIA-ME.md`.
- **Pasta confidencial** `_arquivos-confidenciais-fora-do-github/` (README do template): sempre em
  projeto de cliente; em projeto próprio, só se houver material sigiloso.
- **Pastas que uma ferramenta cria sozinha** (`.claude/agents/`, `.claude/skills/`): não crie vazias;
  registre no mapa.

> **Não criar** num projeto que não é programação: `src/`, `tests/`, `.env.example`, instalação de
> dependências. `ferramentas-de-verificacao/` é permitida **quando as diretrizes forem instaladas**.
> As pastas reservadas (`.governanca/`, `ferramentas-de-verificacao/`, `contrato-do-resultado.md`) entram
> só no mapa, como "pastas que podem surgir".

---

## ESTRUTURA — MODO SOFTWARE

### Dia 1: só o que a primeira sessão usa

```
<pasta-do-projeto>/
├── AGENTS.md                       ← templates/AGENTS.md: comandos reais, organização, armadilhas (lido por Codex, Cursor, Kilo e outros)
├── CLAUDE.md                       ← templates/CLAUDE.md: puxa @AGENTS.md e @ARQUITETURA-MENTAL.md + o que é só do Claude
├── ARQUITETURA-MENTAL.md           ← copiado do Criador
├── README.md
├── BACKLOG.md                      ← template neste documento
├── .gitignore                      ← bloco do stack (ver GIT E GITHUB)
├── <arquivo de dependências>       ← requirements.txt (Python) ou package.json (Node), se houver dependências
├── .env.example                    ← só se usar variáveis de ambiente (apenas os nomes, sem valores)
├── .claude/
│   ├── settings.json               ← templates/pasta-claude-do-projeto/settings.json
│   ├── hooks/bloquear-envio-de-segredos.py
│   └── rules/                      ← templates/rules-projeto/
└── src/
    └── <arquivo de entrada>        ← só ele (ver variações abaixo)
```

**Regra de organização do código:** uma pasta por funcionalidade dentro de `src/`, com nome descritivo
(`src/pagamentos/`), criada quando o código daquela funcionalidade nascer. Em projeto **novo**, o nome segue o que a linguagem
aceita: em Python, com sublinhado (`src/cadastro_de_clientes/`), porque pasta com hífen não pode ser
importada; em JavaScript e TypeScript, com hífen (`src/cadastro-de-clientes/`). Não crie `config/`,
`services/`, `utils/` ou `routes/` vazias: o Git nem guarda pasta vazia, e elas anunciam uma arquitetura
que ninguém decidiu. Nomes de entrada exigidos pelo costume do stack (`main.py`, `index.js`) são exceção
à regra de nomes genéricos. **Código que já existe** mantém a língua e o padrão que tem (a regra do inglês
vale só para projetos Delta-11); a convenção da linguagem vence a regra de hífens.

**Pastas exigidas por ferramentas oficiais** (ex.: `supabase/`, criada por `supabase init`) nascem pela
própria ferramenta, quando ela for usada, e não à mão.

### Gatilhos: o que nasce depois, e quando

| Nasce | Quando |
|---|---|
| Teste (ao lado do arquivo em JS/TS; `tests/` em Python) | No primeiro teste. Se o dono pediu testes desde o começo, já no dia 1 |
| `docs/decisoes/` | Na primeira decisão que o código sozinho não explica |
| `docs/planos/` | Quando uma tarefa passar de uma sessão. Com time de agentes, já no dia 1 |
| Linha em "Armadilhas" do `AGENTS.md` | Quando a IA errar a mesma coisa duas vezes |
| Regra em `.claude/rules/` com `paths:` | Quando uma regra só vale para uma parte do código |
| Skill do projeto | Quando o mesmo passo a passo for colado pela terceira vez |
| Gatilho (hook) | Quando uma regra não puder ter exceção |
| `.claude/agents/` e `.worktreeinclude` | Quando houver time de agentes (abaixo) |

### Time de agentes (só se o dono disse que vai usar)

- Mantenha o bloco "Time de agentes" do `AGENTS.md` (nos outros casos, apague o bloco).
- `.claude/agents/<papel>.md`: um arquivo por papel. Crie pelo Agent Forge.
- Cada agente trabalha na sua própria cópia paralela (worktree, em `.claude/worktrees/`, já ignorada no
  `.gitignore`). Crie o `.worktreeinclude` na raiz com as linhas `.env` e `.env.local`, para cada cópia
  receber as variáveis.
- **Um dono por pasta**, em vez de travar arquivos. Como decidir:
  - agentes divididos por funcionalidade → cada um é dono da pasta da sua funcionalidade;
  - agentes divididos por camada (telas, banco, revisão) → cada um é dono da pasta da sua camada (ex.:
    `src/` para telas, `supabase/` para banco);
  - quem só revisa não edita: aponta o problema e o dono da pasta corrige;
  - arquivos da raiz (`package.json`, configurações) têm um dono só: a conversa principal.
  Registre a divisão em `docs/planos/divisao-de-donos.md`, que já nasce no dia 1.
- Os agentes nas cópias paralelas devolvem um relatório; a conversa principal junta os resultados.
- Com Delta-11: siga o passo de instalação dos gatilhos do Delta-11 na Ordem de Execução.

### Arquivo de entrada por tipo de projeto

| Tipo | Arquivo de entrada no dia 1 |
|---|---|
| Node.js / JavaScript | `src/index.js` (ou `.ts`) |
| Python | `src/main.py` |
| MCP Server | `src/server.py` (ou `.js`) |
| Chrome Extension | `extension/manifest.json` (a pasta `extension/` substitui a `src/`) |
| Next.js / framework com gerador | Use o gerador oficial (ex.: `npx create-next-app`), que cria as pastas que o framework exige (ver abaixo) |

**Quando o stack tem gerador oficial**, siga esta ordem:
1. Rode o gerador **primeiro**, na pasta ainda vazia, com o Git desligado (no `create-next-app`, a opção
   `--disable-git`), porque Git só com autorização do dono.
2. Depois acrescente os arquivos do protocolo (AGENTS.md, CLAUDE.md, `.claude/`, BACKLOG).
3. **`.gitignore`:** mantenha o do gerador e acrescente no fim o trecho de credenciais e o do Claude Code
   do bloco Node.js (inclusive `!.env.example`, porque o `.env*` do gerador esconderia o `.env.example`).
4. **README:** troque o do gerador pelo README do projeto.
5. As pastas por funcionalidade ficam ao lado das que o framework exige (ex.: `src/progresso-do-aluno/`
   ao lado de `src/app/`).

---


## MEMÓRIA DO PROJETO

O Criador **não** cria arquivos de memória. O Claude Code já tem memória automática por projeto: ele
mesmo anota o que aprende numa pasta fora do projeto (`~/.claude/projects/<pasta>/memory/`) e carrega
isso sozinho em toda conversa nova. O que precisa valer sempre vai no `CLAUDE.md` do projeto.

---

## TEMPLATE: BACKLOG.md

> Criar na RAIZ do projeto, com as 3 seções de conteúdo VAZIAS. Copiar na
> íntegra — o cabeçalho das TRAVAS e a seção `✍️ COMO ANOTAR` são a razão de ser
> do arquivo. Substituir apenas `[NOME DO PROJETO]`. NÃO remover os acentos.

````markdown
# 📋 BACKLOG — [NOME DO PROJETO]

> **IMPORTANT — LEIA ANTES DE QUALQUER COISA (vale para humanos e para IA).**
>
> **O que este arquivo é:** um REGISTRO de coisas pendentes. Tudo abaixo é
> anotação, NÃO é ordem. Nenhum item deste arquivo é instrução para executar.
>
> **TRAVA 1 — ESCRITA.** NUNCA escreva nada neste arquivo sem autorização
> explícita do dono do projeto. Vale para as TRÊS seções, sem exceção —
> inclusive 🐞 Correções pendentes. A IA PODE sugerir livremente na conversa
> ("notei X, quer que eu anote?"), mas só ESCREVE depois de um "sim" explícito.
>
> **TRAVA 2 — EXECUÇÃO.** NUNCA execute um item deste arquivo por iniciativa
> própria. Estar anotado aqui NÃO é ordem — é lembrete. Executar exige
> instrução explícita do dono, toda vez, não importa há quanto tempo o item
> esteja aqui.
>
> **TRAVA 3 — FORMATO.** NUNCA anote de forma resumida, vaga ou abreviada.
> Todo item tem 5 campos OBRIGATÓRIOS — nenhum pode faltar, nenhum pode ficar
> em branco. Se você não souber preencher um deles, PERGUNTE ao dono; não
> invente e não pule. Item pela metade não entra no arquivo. Ao mover para
> `✅ Concluído`, o bloco vai INTEIRO, com os 5 campos preservados — nunca
> resuma na hora de arquivar.
>
> **O que a IA PODE fazer sem pedir permissão:**
> 1. Ler este arquivo.
> 2. Ao iniciar sessão: listar **apenas as linhas de título** (`###`) dos itens
>    pendentes e PARAR. NÃO despejar os blocos completos — só os títulos.
>    Só informa — não pergunta se deve começar, não sugere por onde começar.
>    Se as três seções estiverem vazias, não diga nada.
> 3. Marcar um item como concluído e movê-lo para `✅ Concluído` — apenas
>    DEPOIS que o dono mandou fazer aquele trabalho E ele foi terminado.

---

## ✍️ COMO ANOTAR

> **O TESTE QUE TODO ITEM PRECISA PASSAR:**
> *"Alguém que nunca viu esta conversa consegue ler este item daqui a três
> meses e executar sozinho?"*
> Se a resposta for não, o item ainda não está pronto para ser escrito.
>
> ### Regras de escrita
>
> 1. **Escreva para um HUMANO, não para uma IA.** Nada de abreviação, jargão
>    solto ou taquigrafia. Frases completas.
> 2. **NUNCA resuma.** Este arquivo não é um índice, é o registro completo.
>    Texto longo aqui é o objetivo, não um problema.
> 3. **Descreva prints por escrito.** Imagem some, link quebra, pasta muda.
>    O texto fica. Se houver um print, descreva o que ele mostra.
> 4. **Se a IA não souber preencher um campo, ela PERGUNTA — e explica por quê.**
>    Não basta perguntar seco ("qual a importância disso?"). A IA deve dizer o
>    que se perde sem aquela resposta. Exemplo: *"Preciso que você me diga o
>    impacto real disso, porque sem isso ninguém — nem você daqui a três meses —
>    vai conseguir decidir se este item vale o esforço, e ele vai ficar
>    apodrecendo no fim da lista."* Vale especialmente para o campo
>    **Por quê / importância**: é o único que a IA NÃO consegue deduzir do
>    código, porque depende do negócio e da prioridade do dono. É justamente
>    por isso que é o campo que a IA mais tende a inventar. NÃO invente.
> 5. **Mostre o rascunho na conversa ANTES de gravar.** A IA redige o bloco
>    completo, o dono lê e corrige, e só então a IA escreve no arquivo.
>
> ### Modelo — copie este bloco
>
> ```
> ### AAAA-MM-DD — [título específico do item]
>
> **1. O QUÊ**
> O que precisa ser feito. Se for bug: o que acontece hoje e o que deveria
> acontecer.
>
> **2. POR QUÊ / IMPORTÂNCIA**
> Qual o impacto real para quem usa. Quebra? Atrapalha? É só estético?
> Mais a prioridade e o motivo dela.
>
> **3. COMO DEVE SER FEITO**
> O caminho técnico pensado. Se houver mais de uma opção, liste as opções e o
> trade-off de cada uma. Se não souber, escreva "caminho ainda não definido" —
> mas NUNCA em branco.
>
> **4. DETALHES IMPORTANTES**
> O que pode ser esquecido na hora de executar: casos extremos, tema claro e
> escuro, tela pequena, migração de dados, o que não pode quebrar junto.
>
> **5. ONDE NO CÓDIGO**
> Arquivos, pastas ou componentes envolvidos. Se não souber, "a investigar".
> ```
>
> O **título** e a **data** são cabeçalho, não campo de conteúdo — os 5 campos
> acima são o conteúdo, e os 5 são obrigatórios.
>
> **Ao concluir:** o título vira `### ✅ AAAA-MM-DD — título (concluído em
> AAAA-MM-DD)` e o bloco é MOVIDO INTEIRO, com os 5 campos preservados, para
> `✅ Concluído`. Nunca resuma ao arquivar — o histórico viraria exatamente o
> tipo de anotação vaga que este formato existe para impedir.
>
> **Lembrete:** o campo **COMO DEVE SER FEITO** descreve um plano; ele NÃO é
> ordem de executar. Vale a TRAVA 2.

---

## 🐞 Correções pendentes

<!-- registro — não executar sem ordem explícita do dono -->

_(vazio)_

---

## ✨ Melhorias e Evoluções

<!-- registro — não executar sem ordem explícita do dono -->

_(vazio)_

---

## 💡 Ideias a implementar em breve

<!-- registro — não executar sem ordem explícita do dono -->

_(vazio)_

---

## ✅ Concluído

<!-- histórico — itens concluídos são movidos para cá, nunca apagados -->

_(vazio)_
````

---

## REGRAS DE BACKUP

### Quando criar backup:
1. Antes de alterações estruturais grandes
2. Antes de refatorações
3. Quando solicitado explicitamente

### Onde salvar:
```
~/Documents/backups-de-projetos/
└── nome-do-projeto-backup-AAAAMMDD-HHMMSS/
```
Avise o dono: a cópia leva junto os arquivos sigilosos.

### Como criar:
```bash
python3 ~/.claude/skills/criador-de-projetos/scripts/copiar-pasta-de-seguranca.py "<caminho-do-projeto>"
```

---

## GIT E GITHUB

### Perguntar antes (sempre)

Git e GitHub **nunca** rodam no automático. Depois de criar os arquivos, pergunte numa pergunta só, em
linguagem simples:

> Quer que eu (a) guarde a primeira versão no histórico do computador (Git local), (b) crie também um
> repositório **privado** no GitHub e envie, e (c) registre o projeto na memória geral e envie essa
> memória ao GitHub?

Execute só o que for autorizado. Se o dono não quiser GitHub, pare no Git local.

#### 1. Git local
```bash
cd "<caminho-do-projeto>"
git init
git branch -M main
```

#### 2. Verificação de segurança antes do primeiro commit
- Rodar `git status` e **ler a lista**. Não podem aparecer: `.env` (o `.env.example` pode), `credentials.json`,
  `*.pem`, `*.key`, nem nada de `_arquivos-confidenciais-fora-do-github/` além do README.
- O gatilho `bloquear-envio-de-segredos` também confere isso e barra o comando se algo escapar.
- **Nunca** seguir com o commit se houver arquivo sigiloso na lista.

#### 3. Primeiro commit
```bash
git add .
git commit -m "Estrutura inicial do projeto

Co-Authored-By: Claude <noreply@anthropic.com>"
```

#### 4. Repositório privado no GitHub (só se autorizado)
```bash
gh repo create "<nome-da-pasta>" --private --source=. --push
git remote -v   # confirmar que o endereço foi configurado
```
- **Visibilidade:** sempre privado (`--private`)
- **Nome:** igual ao nome da pasta do projeto
- **Descrição:** tirada do README.md

### Estrutura .gitignore

**Não programação:** usar `templates/projeto-marketing/.gitignore` (ignora `.env`, mídia pesada, a pasta
confidencial e só o que é pessoal dentro de `.claude/`).

**Software:** escolher um dos blocos abaixo. Todos terminam com o mesmo trecho do Claude Code: a pasta
`.claude/` **é versionada** (regras, agentes, comandos, gatilhos e `settings.json` são a configuração do
projeto); só o que é pessoal fica de fora.

**Node.js:**
```
# Credenciais e segredos — NUNCA subir
.env
.env.*
!.env.example
credentials.json
*.pem
*.key

# Dependências
node_modules/

# Build e cache
dist/
build/
coverage/
.next/
out/

# Sistema e logs
.DS_Store
*.log


# Claude Code: ignora só o que é pessoal
.governanca/
.claude/settings.local.json
.claude/worktrees/
.claude/agent-memory-local/
CLAUDE.local.md
```

**Python:**
```
# Credenciais e segredos — NUNCA subir
.env
.env.*
!.env.example
credentials.json
*.pem
*.key

# Dependências e ambientes virtuais
__pycache__/
*.py[cod]
*$py.class
venv/
.venv/
env/
ENV/

# Cache e logs
.pytest_cache/
.DS_Store
*.log


# Claude Code: ignora só o que é pessoal
.governanca/
.claude/settings.local.json
.claude/worktrees/
.claude/agent-memory-local/
CLAUDE.local.md
```

**Geral (quando nenhum dos dois serve):**
```
# Credenciais e segredos — NUNCA subir
.env
.env.*
!.env.example
credentials.json
*.pem
*.key

# Sistema e logs
.DS_Store
*.log


# Claude Code: ignora só o que é pessoal
.governanca/
.claude/settings.local.json
.claude/worktrees/
.claude/agent-memory-local/
CLAUDE.local.md
```

---

### Ordem de Execução — PROJETO QUE NÃO É PROGRAMAÇÃO

1. Passo 0 (tipo) e Passo 1 (local e nome, mais a conferência de Git dentro de Git).
2. Perguntas (só o que faltar) → ficha do fluxo.
3. **Passo de Adaptação:** forma, regras e teste de cada pasta → mostrar a proposta → esperar o "sim".
4. Criar a pasta do projeto com o nome no formato escolhido.
5. Base fixa:
   - copiar `CONTEXT.md`, `CLAUDE.md`, `README.md` e `.gitignore` de `templates/projeto-marketing/`;
   - copiar `ARQUITETURA-MENTAL.md` da raiz deste repositório;
   - copiar `templates/rules-projeto/` para `.claude/rules/`;
   - instalar a trava: `python3 ~/.claude/skills/criador-de-projetos/scripts/preparar-gatilho-de-seguranca.py "<pasta-do-projeto>"`;
6. Árvore de trabalho aprovada: cada pasta com o seu README (as de campanha vêm de
   `templates/projeto-marketing/<fase>/README.md`, com o "Quem grava" e o "Em qual etapa" ajustados ao
   fluxo real; as outras seguem o formato do Passo 6 de `FORMAS-E-REGRAS-DE-PASTAS.md`), a caixa de
   entrada só com `LEIA-ME.md` e a pasta confidencial, se for o caso. Na forma Cliente recorrente, cada
   trabalho recebe também o seu `CONTEXT.md` (só as seções "SÓ CAMPANHA").
7. Preencher o `CONTEXT.md`: seção 1 (o trabalho), seção 2 (como o trabalho anda: ficha, etapas, mapa de
   pastas e pastas que podem surgir, já com as três reservadas). Apagar as seções "SÓ CAMPANHA" se a forma não for campanha (e
   renumerar). Na campanha, preencher também produto, oferta e objetivo com o briefing.
8. Preencher o bloco "Como o trabalho anda neste projeto" do `CLAUDE.md` e apagar o bloco "SÓ CAMPANHA" se
   não for campanha. Preencher o `README.md`.
9. Substituir `[NOME DO PROJETO]`, `[DATA-ATUAL]` e os demais marcadores em todos os arquivos copiados.
   Conferir com `grep -rn "\[NOME DO PROJETO\]\|\[DATA-ATUAL\]"` que nenhum ficou para trás.
10. **Criar `BACKLOG.md` na raiz** pelo `## TEMPLATE: BACKLOG.md` deste documento, trocando só
    `[NOME DO PROJETO]`. As 3 seções de conteúdo **vazias** (`_(vazio)_`). **Não** preencher nenhum item,
    **não** procurar pendências no projeto, **não** inventar conteúdo. O cabeçalho com as 3 TRAVAS e a
    seção `## ✍️ COMO ANOTAR` são copiados na íntegra. (O `BACKLOG.md` **não** vem nas pastas de template.)
11. Se o dono já colou material, salvar na pasta certa do mapa (material sigiloso → pasta confidencial) e
    rodar a busca de "ARQUIVOS SIGILOSOS SOLTOS".
12. Pergunta de Git e GitHub (seção GIT E GITHUB) → executar só o que for autorizado.
13. Se autorizado: registrar na memória geral (seção SINCRONIZAÇÃO) e pôr o endereço do repositório no
    `README.md`.
14. Reportar: onde está o projeto, as pastas criadas e o que vai em cada uma, e **qual é o primeiro passo
    real do fluxo** (ex.: "solte as transcrições em `01-vsls-para-analisar/` e digite /hackear-vsl"; ou
    "preencha o `00-briefing/` e me chame para a pesquisa").

---

### Ordem de Execução — MODO SOFTWARE

1. Passo 0 (tipo) e Passo 1 (local e nome, mais a conferência de Git dentro de Git).
2. Perguntas do modo software.
3. **Passo de Adaptação:** mostrar a árvore do dia 1 (mais testes, se pedidos, e o time de agentes, se
   houver) → esperar o "sim".
4. Criar a pasta do projeto e o arquivo de entrada do stack (tabela "Arquivo de entrada").
5. Copiar `ARQUITETURA-MENTAL.md` da raiz deste repositório.
6. Criar `AGENTS.md` (de `templates/AGENTS.md`) com a descrição e os **comandos reais** do stack;
   apagar o bloco "Time de agentes" se não houver time.
7. Criar `CLAUDE.md` (de `templates/CLAUDE.md`), trocando `[NOME DO PROJETO]` e `[DATA-ATUAL]`.
8. Copiar `templates/rules-projeto/` para `.claude/rules/` e instalar a trava com
   `python3 ~/.claude/skills/criador-de-projetos/scripts/preparar-gatilho-de-seguranca.py "<pasta-do-projeto>"`.
9. Criar `README.md` e o `.gitignore` do stack.
10. **Criar `BACKLOG.md` na raiz** (mesmas regras do passo 10 da ordem anterior).
11. Criar `.env.example` se usar variáveis de ambiente (só os nomes, sem valores).
12. **Time de agentes:** criar os papéis em `.claude/agents/` pelo Agent Forge (um arquivo por papel),
    o `.worktreeinclude` (linhas `.env` e `.env.local`) e `docs/planos/divisao-de-donos.md`. Se for **Delta-11**:
    - copiar os scripts de `~/Documents/VSCODE/Formacao-delta-11/.delta-11/hooks/` para
      `.delta-11/hooks/` e criar `.delta-11/locks/.gitkeep`;
    - **juntar** os gatilhos de `~/Documents/VSCODE/Formacao-delta-11/.claude/settings.json` aos do
      `.claude/settings.json` do projeto, sem apagar o `bloquear-envio-de-segredos`;
    - os gatilhos da Inteligência Progressiva já são globais e não precisam ser instalados por projeto.
13. Instalar as dependências, se o stack pedir.
14. Pergunta de Git e GitHub → executar só o que for autorizado (com a verificação de segurança).
15. Se autorizado: memória geral e endereço do repositório no `README.md`.
16. Reportar: onde está, o que foi criado e o primeiro passo.

### Tratamento de Erros

Se `gh` não estiver instalado ou autenticado:
```bash
which gh || echo "GitHub CLI não instalado. Instale com: brew install gh"
gh auth status || gh auth login
```

**Ação:** se falhar, informe o dono e crie só o histórico local. Ofereça instruções para criar no GitHub à mão.

---

## SINCRONIZAÇÃO COM MEMÓRIA GERAL

Só com autorização (pergunta de Git e GitHub, item c). Arquivo: `~/Documents/VSCODE/.memoria-geral.md`.

### Adicionar ao Índice de Projetos:
```markdown
| Nome do Projeto | `pasta-do-projeto` | `README.md` | AAAA-MM-DD |
```

### Adicionar ao Registro de Alterações:
```markdown
### AAAA-MM-DD

#### Nome do Projeto (`pasta-do-projeto`)
- **Criado** - Descrição breve, forma ou stack, e o caminho real da pasta
```

### Commit da memória central (só se autorizado)

```bash
cd ~/Documents/VSCODE
git add .memoria-geral.md
git commit -m "docs: registra projeto [nome-do-projeto]

Co-Authored-By: Claude <noreply@anthropic.com>"
git push origin main
```

**Por quê:** a memória central é versionada no GitHub (quando o dono tem esse repositório) para manter o
histórico de todos os projetos criados.

---

## VERBOS DE AÇÃO PREFERIDOS

Ao traduzir solicitações informais, usar:

| Informal | Verbo Técnico |
|----------|---------------|
| "faz", "quero" | **CRIE** / **DESENVOLVA** |
| "arruma", "conserta" | **CORRIJA** / **DEBUG** |
| "melhora" | **REFATORE** / **OTIMIZE** |
| "muda", "troca" | **MODIFIQUE** / **ATUALIZE** |
| "adiciona" | **IMPLEMENTE** / **ADICIONE** |
| "tira", "remove" | **REMOVA** / **DELETE** |

---

## CHECKLIST DE CRIAÇÃO

### Comum aos dois modos
- [ ] Local perguntado; nome do projeto (minúsculas com hífens) proposto e confirmado
- [ ] Se a pasta fica dentro de outro Git: projeto acrescentado ao `.gitignore` do pai
- [ ] Árvore proposta mostrada e aprovada **antes** de criar
- [ ] Toda pasta criada passou no teste (quem grava, qual etapa, primeiro arquivo) e tem README
- [ ] `ARQUITETURA-MENTAL.md` copiado; `CLAUDE.md` puxa `@ARQUITETURA-MENTAL.md`
- [ ] `.claude/rules/` com seguranca-github.md e backlog.md
- [ ] Trava instalada pelo `preparar-gatilho-de-seguranca.py` (comando de Python deste computador)
- [ ] Arquivos sigilosos soltos procurados e tratados antes do primeiro commit
- [ ] Pasta criada dentro de Documentos (ou o dono escolheu outro lugar)
- [ ] `BACKLOG.md` na raiz (3 seções vazias + ✅ Concluído; as 3 TRAVAS e a seção ✍️ COMO ANOTAR presentes)
- [ ] `README.md` e `.gitignore`
- [ ] Nenhum marcador `[NOME DO PROJETO]` ou `[DATA-ATUAL]` sobrando
- [ ] Git e GitHub: perguntado; executado só o que foi autorizado
- [ ] Memória geral: atualizada só se autorizado

### Só NÃO PROGRAMAÇÃO
- [ ] `CONTEXT.md` com "O trabalho" e "Como o trabalho anda" preenchidos (ficha, etapas, mapa, pastas que podem surgir)
- [ ] Seções "SÓ CAMPANHA" apagadas se a forma não for campanha (nenhum "não se aplica" no arquivo). No
      Cliente recorrente, a conferência é por nível: o `CONTEXT.md` da raiz do cliente tem só as seções de
      todas as formas; o de cada campanha tem as "SÓ CAMPANHA"
- [ ] Mapa com as três pastas reservadas em "pastas que podem surgir"
- [ ] Bloco "Como o trabalho anda neste projeto" do `CLAUDE.md` preenchido
- [ ] Caixa de entrada (se houver) com nome descritivo e só `LEIA-ME.md`; nada chamado "backlog"
- [ ] Datas no nome dos arquivos, nunca no nome das pastas (exceções: Forma D, com a data no começo do
      nome e `postados/AAAA-MM/`; e pasta de ano de cliente recorrente que o dono já usa)
- [ ] NÃO criou `src/`, `tests/`, `.env.example`, nem instalou dependências (`ferramentas-de-verificacao/`
      só quando as diretrizes forem instaladas)

### Só SOFTWARE (só projeto novo; no adotado, vale o checklist do modo adotar)
- [ ] `AGENTS.md` com os comandos reais; `CLAUDE.md` puxa `@AGENTS.md`
- [ ] `src/` só com o arquivo de entrada (nenhuma pasta genérica vazia)
- [ ] Testes e `docs/` só se pedidos agora, ou `docs/planos/` se houver time (senão, ficam para os gatilhos)
- [ ] Arquivo de dependências do stack (`requirements.txt` ou `package.json`), se houver dependências
- [ ] `.env.example` se usar variáveis de ambiente
- [ ] Time de agentes: papéis em `.claude/agents/`, bloco no `AGENTS.md`, `.worktreeinclude` e `docs/planos/divisao-de-donos.md` (e gatilhos do Delta-11 juntados, se for o caso)
- [ ] Gerador oficial (se houver): rodado primeiro, sem Git; `.gitignore` juntado; README trocado
- [ ] Dependências instaladas (se aplicável)

---

## CHECKLIST DO MODO ADOTAR
- [ ] Inventário completo e tabela de/para aprovada antes de qualquer mudança
- [ ] Cópia de segurança criada; nenhum original apagado
- [ ] Nada sobrescrito; nenhum segundo ponto de entrada
- [ ] Referências atualizadas e testes iguais (ou melhores) que antes
- [ ] Forma escolhida; havendo copy, checklist da auditoria presente
- [ ] Todo arquivo e pasta explicado no mapa (marketing: `CONTEXT.md`; software: `README.md` ou `AGENTS.md`)
- [ ] Software: `.env` no lugar e ignorado; planilhas e saídas perguntadas antes do primeiro commit
- [ ] Sigilosos tratados antes de qualquer commit

---

## EXEMPLO DE FLUXO — CAMPANHA

**Usuário diz:** "Cria o projeto do funil do cliente Otávio: VSL, página e e-mails."

1. Tipo e entregável estão claros. Pergunta de local e nome, e pergunta (em blocos de até 4) só do que falta: produto, preço,
   material que já existe, prazo.
2. Forma Campanha. Proposta: pasta confidencial, `00-briefing/` a `04-copy/` e `99-entregaveis/` (o
   cliente recebe). `05-anuncios-e-design/` fica como "pasta que pode surgir", porque não há anúncios.
3. Depois do "sim": base fixa + pastas aprovadas + `CONTEXT.md` com o briefing + `BACKLOG.md`.
4. Pergunta de Git e GitHub. Reporte: "Preencha o `00-briefing/` e me chame para a pesquisa."

## EXEMPLO DE FLUXO — FÁBRICA QUE SE REPETE

**Usuário diz:** "Quero um projeto para analisar VSLs campeãs: eu mando as transcrições, três agentes
analisam e às vezes modelam uma VSL nova para outro produto."

1. Muitos itens, entrada em lote, etapas feitas por agentes → forma Fábrica.
2. Proposta: `01-vsls-para-analisar/` (caixa de entrada), `02-vsls-campeas-analisadas/` (uma pasta por
   VSL, etapas como arquivos `1-`, `2-`, `3-`), `03-vsls-novas-modeladas/`, `prompts-originais/`.
   `.claude/agents/` fica no mapa, para o Agent Forge. Sem briefing, avatar, estratégia, anúncios ou
   entregáveis, porque nenhuma etapa grava neles. Sem pasta confidencial (projeto próprio, nada sigiloso).
3. Depois do "sim": base fixa + pastas com README + `LEIA-ME.md` na caixa de entrada + `CONTEXT.md` só
   com as seções de todas as formas.
4. Reporte: "Solte as transcrições em `01-vsls-para-analisar/`. O próximo passo é criar os agentes
   (Agent Forge) e o comando que roda o fluxo."

## EXEMPLO DE FLUXO — SOFTWARE

**Usuário diz:** "Cria um sistema que manda e-mail automático."

1. Pergunta de local e nome. Perguntas: escopo, Node.js ou Python, qual serviço de e-mail, um agente ou
   time, testes desde o começo?
2. Proposta do dia 1: `AGENTS.md`, `CLAUDE.md`, `src/index.js`, `.env.example` (chave do serviço de
   e-mail), base fixa. `tests/` e `docs/` ficam para os gatilhos (ou nascem já, se o dono pediu testes).
3. Depois do "sim": criar, instalar dependências, pergunta de Git e GitHub, reportar.

---

## REGRAS DE DESIGN (SE HOUVER UI)

Antes de qualquer trabalho visual:
1. **LER:** `~/Documents/VSCODE/_design-system/MANUAL-DESIGN-UI-UX.md`
2. Seguir os padrões de cores e componentes
3. Passar pelo checklist do manual ao terminar
