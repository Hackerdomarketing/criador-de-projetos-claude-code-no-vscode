# Criador de Projetos
<a name="english"></a>

<p align="center"><img src="docs/capa-en.jpg" alt="Criador de Projetos: folders that follow how your work flows." width="100%"></p>

<p align="center">
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-black.svg" alt="License: MIT"></a>
<a href="https://code.claude.com/docs/en/skills"><img src="https://img.shields.io/badge/Claude%20Code-skill-b91c1c.svg" alt="Claude Code skill"></a>
<a href="instalar.py"><img src="https://img.shields.io/badge/Mac%20%7C%20Windows%20%7C%20Linux-installer-333.svg" alt="Mac, Windows and Linux installer"></a>
<a href="#pt-br"><img src="https://img.shields.io/badge/README-EN%20%7C%20PT--BR-555.svg" alt="README in English and Portuguese"></a>
</p>

[Leia em português (Brasil)](#pt-br)

**A Claude Code skill that builds the folder structure of your project around how the work actually flows, and keeps client secrets off GitHub.**

You ask Claude for "a new VSL project" and get the same seven folders every time, half of which stay empty forever. Three weeks later nobody remembers where the approved copy lives, and a file called `client-passwords.txt` is one `git add` away from a public repository.

Criador de Projetos asks how your work moves (what comes in, which steps it goes through, who does each step, what comes out), shows you the folder tree in plain language, and creates it only after you say yes. Every folder has to pass three questions: *who writes here, which step fills it, what is the first file*. A folder that fails does not get created.

## What makes it different

![Where does this file go? Before: “ORGANIZED”, a man labels yet another empty drawer while client-passwords.txt slides into the GitHub mail slot. After: EVERY FOLDER HAS A JOB. 6 of 6 secret files blocked in tests.](docs/comparacao-en.jpg)

| | Usual "create a project" prompt | Criador de Projetos |
|---|---|---|
| Folders come from your workflow | ❌ fixed template | ✅ 5 shapes: product campaign, repeating factory, recurring client, ongoing content, one-off study |
| Shows the tree before creating | ❌ | ✅ |
| Adopts a folder you already have | ❌ starts over | ✅ inventory, from/to table, safety copy, merge without overwriting |
| Blocks secrets from going to GitHub | ❌ | ✅ a hook stops `git add`, `commit` and `push` when a sensitive file is in the way |
| Works on Mac, Windows and Linux | ❌ | ✅ detects the system before installing anything |
| Asks before Git or GitHub | ❌ | ✅ |
| Sensitive file names blocked in tests | no lock | **6 of 6** |

## See it working

![How Criador de Projetos works: 1 asks how the work flows, 2 picks the shape, 3 shows the tree, 4 creates after your yes, including the lock that keeps secrets off GitHub.](docs/fluxo-en.jpg)

You type, inside Claude Code:

```
create a project for analyzing winning VSLs and modeling new ones
```

Claude asks where to put it, asks only what is missing about the flow, and then shows a proposal like this one (the "repeating factory" shape, taken from the skill's rules):

```
01-vsls-to-analyze/                       ← inbox: you drop the files here
02-winning-vsls-analyzed/
    <vsl-name>/
        <vsl-name>-1-original-text-<YYYY-MM-DD>.md
        <vsl-name>-2-deconstruction-<YYYY-MM-DD>.md
        <vsl-name>-3-neuropsychological-extraction-<YYYY-MM-DD>.md
03-new-modeled-vsls/
original-prompts/                         ← fixed material, never edited
```

Nothing is created until you approve. Each item has its own folder, and its steps are numbered files inside it. That way you can tell at a glance which VSL skipped a step.

### The lock in action

In tests, including a real Claude Code session, the blocker stopped `git add` whenever files such as `logins-hotmart.txt`, `faturamento 2026.xlsx`, `nda-assinado.pdf`, `.env`, `chave.pem` or `servidor.key` were in the folder, and it let normal copy and script files through.

This is what Claude Code shows when a sensitive file is in the folder:

![The hook blocks git add -A and lists logins-hotmart.txt as a sensitive file.](docs/resultado-en.jpg)

<sub>Translated from the real run, which was in Portuguese. [See the original](docs/resultado-pt.jpg).</sub>

## Install

**Requirements:** [Claude Code](https://github.com/anthropics/claude-code), Python 3 and Git. The [GitHub CLI](https://cli.github.com/) is optional and only needed if you want the project on GitHub.

**Mac and Linux (Terminal):**

```bash
git clone https://github.com/Hackerdomarketing/criador-de-projetos-claude-code-no-vscode.git "$HOME/Documents/instaladores-de-skills/criador-de-projetos"
python3 "$HOME/Documents/instaladores-de-skills/criador-de-projetos/instalar.py"
```

<details>
<summary><b>Windows (PowerShell)</b></summary>

```powershell
git clone https://github.com/Hackerdomarketing/criador-de-projetos-claude-code-no-vscode.git "$HOME\Documents\instaladores-de-skills\criador-de-projetos"
py -3 "$HOME\Documents\instaladores-de-skills\criador-de-projetos\instalar.py"
```

If `py` does not exist, use `python`.
</details>

<details>
<summary><b>Or ask Claude Code to install it</b></summary>

Paste this into Claude Code:

```
Install the skill from https://github.com/Hackerdomarketing/criador-de-projetos-claude-code-no-vscode : clone it into Documents/instaladores-de-skills/criador-de-projetos and run its instalar.py with the right Python for my system.
```
</details>

The installer:

1. copies the skill to `~/.claude/skills/criador-de-projetos/`;
2. adds the trigger phrases to your `~/.claude/CLAUDE.md`, if they are not there yet;
3. turns off an old memory hook from earlier versions, if it is installed, after making a backup.

**How to know it worked:** open a new Claude Code session and type "create a project". Claude should ask where to put it and how the work flows, instead of creating folders right away.

**To update:** run `git pull` inside the cloned folder, then run `instalar.py` again.

**Coming from the first version?** This is its upgrade. Project memory files are gone: Claude Code already keeps its own memory per project. Naming rules moved to the Mestre em Nomenclatura skill. The new version adds the 5 project shapes, adopting an existing folder and the secret blocker. The first version is still in the [history](https://github.com/Hackerdomarketing/criador-de-projetos-claude-code-no-vscode/tree/5a667fc).

## First use

| Say this | What happens |
|---|---|
| "create a project", "new project", "project for a client's funnel" | Asks the location and the flow, shows the tree, creates it after your yes |
| "create an app", "create a system" | Software mode: a short `AGENTS.md` and `CLAUDE.md` plus a minimal `src/`. Tests and docs are added when they are needed |
| "organize this folder", "I already have a folder", "adopt this project" | Adopt mode: lists what is there, shows a from/to table, makes a safety copy and merges without overwriting. Names in existing code are left alone |
| "where do I put this?" | Answers using the project's folder map |

The skill talks to you in Portuguese.

## What every project gets

| File | What it does |
|---|---|
| `CONTEXT.md` *(non-software)* | The project's brain: the work, how it flows, the folder map |
| `AGENTS.md` *(software)* | Commands, layout and pitfalls, readable by Codex, Cursor and other agents |
| `CLAUDE.md` | Short project instructions |
| `.claude/hooks/bloquear-envio-de-segredos.py` | The hook that blocks sensitive files from reaching GitHub |
| `_arquivos-confidenciais-fora-do-github/` | A folder for client data that never gets versioned |
| `BACKLOG.md` | A list of pending tasks |
| `.gitignore` | Keeps secrets and local files out of Git |

## What is in this repository

| Path | What it is |
|---|---|
| `SKILL.md` | The skill entry point that Claude Code reads |
| `AGENTE.md` | The full protocol for creating and adopting projects |
| `FORMAS-E-REGRAS-DE-PASTAS.md` | The 5 project shapes and the folder rules |
| `ARQUITETURA-MENTAL.md` | How Claude should reason inside the project (copied to each project) |
| `templates/` | Templates for the files and folders above |
| `scripts/` | Installs the secret blocker in a project and makes safety copies |
| `instalar.py`, `instalar.sh` | Installer, plus a shortcut for Mac and Linux |
| `docs/` | The images on this page, in English and Portuguese |

Your projects are created wherever you choose. Safety copies go to `~/Documents/backups-de-projetos/`.

## Works well with

- **Mestre em Nomenclatura**, a skill that names the files and folders inside the map: [repository](https://github.com/Hackerdomarketing/mestre-em-nomeclatura-e-organizacao-de-pastas-e-arquivos).

## Limits

- The blocker judges file **names**, not contents. A password typed inside a copy file, or a photo of a person, needs human eyes.
- Projects created with an older version keep the old blocker until you run `scripts/preparar-gatilho-de-seguranca.py` in them.

## Author and license

Created by **Rafa Marks**. Released under the [MIT License](LICENSE).

---

<a name="pt-br"></a>
# Criador de Projetos

<p align="center"><img src="docs/capa-pt.jpg" alt="Criador de Projetos: pastas que seguem o jeito que o seu trabalho anda." width="100%"></p>

<p align="center">
<a href="LICENSE"><img src="https://img.shields.io/badge/licen%C3%A7a-MIT-black.svg" alt="Licença: MIT"></a>
<a href="https://code.claude.com/docs/en/skills"><img src="https://img.shields.io/badge/Claude%20Code-skill-b91c1c.svg" alt="Skill do Claude Code"></a>
<a href="instalar.py"><img src="https://img.shields.io/badge/Mac%20%7C%20Windows%20%7C%20Linux-instalador-333.svg" alt="Instalador para Mac, Windows e Linux"></a>
<a href="#english"><img src="https://img.shields.io/badge/README-EN%20%7C%20PT--BR-555.svg" alt="README em inglês e português"></a>
</p>

[Read in English](#english)

**Uma skill do Claude Code que monta as pastas do seu projeto a partir de como o trabalho anda de verdade, e que segura os segredos do cliente longe do GitHub.**

Você pede ao Claude "um projeto de VSL" e recebe sempre as mesmas sete pastas, metade delas vazia para sempre. Três semanas depois ninguém lembra onde está a copy aprovada, e um arquivo chamado `senhas-do-cliente.txt` está a um `git add` de ir para o GitHub.

O Criador de Projetos pergunta como o seu trabalho anda: o que entra, por quais etapas passa, quem faz cada etapa e o que sai. Depois mostra a árvore de pastas em linguagem simples e só cria quando você diz "sim". Cada pasta precisa passar por três perguntas: *quem grava aqui, qual etapa enche esta pasta, qual é o primeiro arquivo*. A pasta que não passa não nasce.

## O que muda

![Onde fica este arquivo? Antes: “ORGANIZADO”, um homem etiqueta mais uma gaveta vazia enquanto senhas-do-cliente.txt escorrega para a caixa de correio do GitHub. Depois: CADA PASTA TEM UMA FUNÇÃO. 6 de 6 arquivos sigilosos barrados nos testes.](docs/comparacao-pt.jpg)

| | Pedido comum de "cria um projeto" | Criador de Projetos |
|---|---|---|
| Pastas saem do seu fluxo | ❌ modelo fixo | ✅ 5 formas: campanha de um produto, fábrica que se repete, cliente recorrente, conteúdo contínuo, estudo único |
| Mostra a árvore antes de criar | ❌ | ✅ |
| Adota uma pasta que você já tem | ❌ começa do zero | ✅ inventário, tabela de/para, cópia de segurança, mescla sem sobrescrever |
| Barra segredos a caminho do GitHub | ❌ | ✅ uma trava para o `git add`, o `commit` e o `push` quando há arquivo sigiloso no caminho |
| Funciona no Mac, no Windows e no Linux | ❌ | ✅ reconhece o sistema antes de instalar qualquer coisa |
| Pergunta antes de usar Git ou GitHub | ❌ | ✅ |
| Nomes de arquivos sigilosos barrados nos testes | sem trava | **6 de 6** |

## Veja funcionando

![Como o Criador de Projetos funciona: 1 pergunta como o trabalho anda, 2 escolhe a forma, 3 mostra a árvore, 4 cria depois do seu sim, com a trava que segura segredos longe do GitHub.](docs/fluxo-pt.jpg)

Você digita, dentro do Claude Code:

```
cria um projeto para analisar VSLs campeãs e modelar VSLs novas
```

O Claude pergunta onde colocar e só o que falta sobre o fluxo. Depois mostra uma proposta como esta, a forma "fábrica que se repete", tirada das regras da skill:

```
01-vsls-para-analisar/                    ← caixa de entrada: você solta os arquivos aqui
02-vsls-campeas-analisadas/
    <nome-da-vsl>/
        <nome-da-vsl>-1-texto-original-<AAAA-MM-DD>.md
        <nome-da-vsl>-2-desconstrucao-<AAAA-MM-DD>.md
        <nome-da-vsl>-3-extracao-neuropsicologica-<AAAA-MM-DD>.md
03-vsls-novas-modeladas/
prompts-originais/                        ← material fixo, nunca alterado
```

Nada é criado antes da sua aprovação. Cada item tem a sua pasta, e as etapas viram arquivos numerados dentro dela. Assim dá para ver de relance qual VSL pulou uma etapa.

### A trava em ação

Nos testes, inclusive numa sessão real do Claude Code, a trava parou o `git add` sempre que havia na pasta arquivos como `logins-hotmart.txt`, `faturamento 2026.xlsx`, `nda-assinado.pdf`, `.env`, `chave.pem` ou `servidor.key`, e deixou passar a copy e os roteiros normais.

É isto que o Claude Code mostra quando há um arquivo sigiloso na pasta:

![A trava barra o git add -A e aponta logins-hotmart.txt como arquivo sigiloso.](docs/resultado-pt.jpg)

<sub>Saída real, de 27/12/2026. Trechos longos encurtados.</sub>

## Instalação

**Requisitos:** [Claude Code](https://github.com/anthropics/claude-code), Python 3 e Git. O [GitHub CLI](https://cli.github.com/) é opcional, só se você quiser o projeto no GitHub.

**Mac e Linux (Terminal):**

```bash
git clone https://github.com/Hackerdomarketing/criador-de-projetos-claude-code-no-vscode.git "$HOME/Documents/instaladores-de-skills/criador-de-projetos"
python3 "$HOME/Documents/instaladores-de-skills/criador-de-projetos/instalar.py"
```

<details>
<summary><b>Windows (PowerShell)</b></summary>

```powershell
git clone https://github.com/Hackerdomarketing/criador-de-projetos-claude-code-no-vscode.git "$HOME\Documents\instaladores-de-skills\criador-de-projetos"
py -3 "$HOME\Documents\instaladores-de-skills\criador-de-projetos\instalar.py"
```

Se `py` não existir, use `python`.
</details>

<details>
<summary><b>Ou peça para o Claude Code instalar</b></summary>

Cole isto no Claude Code:

```
Instale a skill de https://github.com/Hackerdomarketing/criador-de-projetos-claude-code-no-vscode : clone em Documents/instaladores-de-skills/criador-de-projetos e rode o instalar.py dela com o Python certo para o meu sistema.
```
</details>

O instalador:

1. copia a skill para `~/.claude/skills/criador-de-projetos/`;
2. coloca as frases de ativação no seu `~/.claude/CLAUDE.md`, se ainda não estiverem lá;
3. desliga um gatilho antigo de memória das versões anteriores, se estiver instalado, depois de fazer uma cópia de segurança.

**Como saber que funcionou:** abra uma conversa nova no Claude Code e digite "cria um projeto". O Claude deve perguntar onde colocar e como o trabalho anda, em vez de sair criando pastas.

**Para atualizar:** rode `git pull` dentro da pasta clonada e depois rode o `instalar.py` de novo.

**Vem da primeira versão?** Esta é a atualização dela. Os arquivos de memória do projeto saíram: o Claude Code já guarda a própria memória de cada projeto. As regras de nomes passaram para a skill Mestre em Nomenclatura. A versão nova traz as 5 formas de projeto, a adoção de uma pasta que já existe e a trava de segredos. A primeira versão continua no [histórico](https://github.com/Hackerdomarketing/criador-de-projetos-claude-code-no-vscode/tree/5a667fc).

## Primeiro uso

| Diga isto | O que acontece |
|---|---|
| "cria um projeto", "novo projeto", "monta o funil do cliente" | Pergunta o local e o fluxo, mostra a árvore e cria depois do seu "sim" |
| "faz um app", "criar um sistema" | Modo software: `AGENTS.md` e `CLAUDE.md` curtos e um `src/` mínimo. Testes e documentação entram quando forem precisos |
| "organiza essa pasta", "já tenho uma pasta", "adota esse projeto" | Modo adotar: lista o que existe, mostra a tabela de/para, faz cópia de segurança e mescla sem sobrescrever. Nomes de código que já existe ficam como estão |
| "onde coloco isso?" | Responde usando o mapa de pastas do projeto |

## O que todo projeto recebe

| Arquivo | O que faz |
|---|---|
| `CONTEXT.md` *(não programação)* | O cérebro do projeto: o trabalho, como ele anda e o mapa das pastas |
| `AGENTS.md` *(software)* | Comandos, organização e armadilhas, para o Codex, o Cursor e outros agentes |
| `CLAUDE.md` | Instruções curtas do projeto |
| `.claude/hooks/bloquear-envio-de-segredos.py` | A trava que impede arquivo sigiloso de chegar ao GitHub |
| `_arquivos-confidenciais-fora-do-github/` | Pasta para dados do cliente que nunca vão para o histórico |
| `BACKLOG.md` | Lista de pendências |
| `.gitignore` | Mantém segredos e arquivos locais fora do Git |

## O que vem neste repositório

| Caminho | O que é |
|---|---|
| `SKILL.md` | A porta de entrada da skill, lida pelo Claude Code |
| `AGENTE.md` | O protocolo completo para criar e adotar projetos |
| `FORMAS-E-REGRAS-DE-PASTAS.md` | As 5 formas de projeto e as regras de pastas |
| `ARQUITETURA-MENTAL.md` | Como o Claude deve raciocinar dentro do projeto (copiado para cada projeto) |
| `templates/` | Modelos dos arquivos e pastas acima |
| `scripts/` | Instala a trava num projeto e faz cópias de segurança |
| `instalar.py`, `instalar.sh` | O instalador e um atalho para Mac e Linux |
| `docs/` | As imagens desta página, em inglês e em português |

Os seus projetos nascem onde você escolher. As cópias de segurança vão para `~/Documents/backups-de-projetos/`.

## Combina com

- **Mestre em Nomenclatura**, a skill que dá nome aos arquivos e pastas dentro do mapa: [repositório](https://github.com/Hackerdomarketing/mestre-em-nomeclatura-e-organizacao-de-pastas-e-arquivos).

## Limites

- A trava julga o **nome** do arquivo, não o conteúdo. Uma senha escrita dentro de um arquivo de copy, ou a foto de uma pessoa, precisa de um olho humano.
- Projetos criados com uma versão anterior continuam com a trava antiga até você rodar `scripts/preparar-gatilho-de-seguranca.py` neles.

## Autor e licença

Criado por **Rafa Marks**. Distribuído sob a [Licença MIT](LICENSE).
