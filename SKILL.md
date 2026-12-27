---
name: criador-de-projetos
description: |
  Cria ou ADOTA projetos com pastas, rules, trava de arquivos sigilosos, BACKLOG e (se autorizado) Git + GitHub privado. Não programação (marketing, copy, VSL, análise, estudo): escolhe a forma pelo fluxo do trabalho e mostra a árvore antes. Software: AGENTS.md e CLAUDE.md enxutos, src/ mínimo. Pasta que já existe: inventário, tabela de/para, mescla sem sobrescrever.
  Use para: criar projeto, montar estrutura de pastas, organizar pasta existente, saber onde colocar arquivos.
  Palavras-chave: cria um projeto, novo projeto, cria as pastas do projeto, projeto de marketing, projeto de copy, projeto de VSL, funil do cliente, cria o funil, monta o projeto do cliente, criar um sistema, faz um app, quero criar, monta um, onde coloco, qual pasta, estrutura de pastas, criador de projetos, organiza essa pasta, já tenho uma pasta, adota esse projeto, coloca o criador nessa pasta.
author: Rafa Marks
created: 2026-06-27
---

## Ativacao Visual

Execute antes de qualquer resposta (silencioso se falhar):
```bash
# No Windows, troque python3 por: py -3 (ou python)
python3 ~/.claude/skills/ascii-art-terminal/splash.py --skill "Criador de Projetos" --theme ocean 2>/dev/null || true
```

## Verificacao de Instalacao (executar em silencio)

Antes de usar esta skill, verifique se a instalacao esta completa:
1. Leia o arquivo ~/.claude/CLAUDE.md e procure a secao "## CRIADOR DE PROJETOS"
2. Se a secao EXISTIR: prossiga normalmente sem mencionar nada ao usuario
3. Se a secao NAO existir: a skill nao foi instalada corretamente. Avise o usuario:
   "Esta skill ainda nao foi instalada completamente. Para funcionar direitinho, rode no terminal
   (Mac e Linux):
   git clone https://github.com/Hackerdomarketing/criador-de-projetos-claude-code-no-vscode.git "$HOME/Documents/instaladores-de-skills/criador-de-projetos"
   python3 "$HOME/Documents/instaladores-de-skills/criador-de-projetos/instalar.py"
   No Windows, o segundo comando comeca com py -3 (ou python) no lugar de python3.
   Me diz quando fizer."
   NAO prossiga ate o usuario confirmar que instalou.

# Criador de Projetos

## Visao Geral

Traduz pedidos informais em projetos completos, **criando so o que o projeto vai usar**. Toda pasta
precisa de alguem que grave nela, de uma etapa que a encha e de um primeiro arquivo previsto.

- **Nao programacao** (marketing, copy, funil, VSL, analise, estudo, conteudo): as pastas saem do fluxo do
  trabalho. Uma campanha de um produto tem fases na raiz; uma fabrica que processa muitos itens (ex.:
  muitas VSLs) tem caixa de entrada + uma pasta por item, com as etapas como arquivos numerados.
  `CONTEXT.md` e o cerebro compartilhado.
- **Software**: `AGENTS.md` + `CLAUDE.md` enxutos, `src/` so com o arquivo de entrada; testes, docs e
  estrutura de time nascem por gatilhos.

## Junto com as outras skills

Ordem: **Criador** (monta ou adota) → **Nomenclatura** (nomes dentro do mapa; no que já existe, só sugere)
→ **Arquitetura de Diretrizes** (travas em cima do que existe). Uma entrevista só, em blocos de até 4.

## Pasta que ja existe

"Organiza essa pasta", "ja tenho uma pasta", "adota esse projeto", "coloca o criador nessa pasta": siga o
**MODO ADOTAR** do AGENTE.md (inventario → tabela de/para → aprovacao → copia de seguranca → mesclar sem
sobrescrever → referencias e testes → explicar cada arquivo no mapa).

## Sistema do computador

Confira se e Mac, Windows ou Linux antes de instalar qualquer coisa (AGENTE.md, "SISTEMA DO COMPUTADOR").

## Fluxo de Trabalho

### Passo 1: Carregar o protocolo

Leia, nesta ordem:
1. **ARQUITETURA-MENTAL.md** — como processar informacao
2. **AGENTE.md** — o protocolo completo dos dois modos
3. **FORMAS-E-REGRAS-DE-PASTAS.md** — so quando o projeto NAO e de programacao (ai e obrigatorio)

### Passo 2: Tipo, local e nome

- Programacao ou nao? Se o pedido ja deixou claro, nao pergunte.
- **Sempre** pergunte o local (sugestao: `~/Documents/VSCODE/` ou `~/Documents/projetos/`). O nome e
  sempre `minusculas-com-hifens`. Avise se o local ja esta dentro de outro Git.

### Passo 3: Perguntas (so o que faltar)

- **Nao programacao:** dono e produto, entregavel, material que ja existe, prazo, e o fluxo: o que entra
  e quem coloca, se repete, etapas e quem faz cada uma, o que cada etapa grava, material fixo e sigiloso.
- **Software:** escopo, stack, integracoes, um agente ou time, testes desde o comeco.

### Passo 4: Adaptar e mostrar antes de criar

Escolha a forma, aplique as regras de `FORMAS-E-REGRAS-DE-PASTAS.md`, passe cada pasta pelo teste e
mostre a arvore proposta em linguagem simples. **So crie depois do "sim".**

### Passo 5: Criar

Siga a "Ordem de Execucao" do AGENTE.md para o modo certo. Git e GitHub: **pergunte antes** e execute so o
que for autorizado.

### Passo 6: Conferir

Confira o checklist do AGENTE.md (bloco comum + bloco do modo) antes de considerar o projeto criado.

## Arquivos de Referencia

| Arquivo | Caminho |
|---------|---------|
| Protocolo do Agente (2 modos) | `AGENTE.md` |
| Formas e regras de pastas (nao programacao) | `FORMAS-E-REGRAS-DE-PASTAS.md` |
| Arquitetura Mental | `ARQUITETURA-MENTAL.md` |
| Regras de Ativacao | `REGRA-ATIVACAO.md` |
| Modelos de nao programacao (campanha) | `templates/projeto-marketing/` |
| Modelos de software | `templates/AGENTS.md`, `templates/CLAUDE.md` |
| Pasta .claude de todo projeto (gatilho de seguranca) | `templates/pasta-claude-do-projeto/` |
| Regras do projeto | `templates/rules-projeto/` |
| Memoria Geral | `~/Documents/VSCODE/.memoria-geral.md` |
