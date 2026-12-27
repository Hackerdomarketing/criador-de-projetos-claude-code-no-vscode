# Regra de Ativação - Criador de Projetos

## Quando Ativar

Este agente deve ser consultado AUTOMATICAMENTE quando detectar palavras-chave:

### Triggers de Criação (geral):
- "cria as pastas de um projeto"
- "cria as pastas do projeto"
- "cria um projeto"
- "novo projeto"
- "criar um sistema"
- "desenvolve um"
- "quero criar"
- "faz um app"
- "preciso de um"
- "monta um"

### Triggers de MARKETING:
- "projeto de marketing"
- "projeto de copy"
- "funil do cliente" / "cria o funil"
- "projeto de VSL"
- "monta o projeto do cliente"
- "novo cliente" (no contexto de copy/funil)

### Triggers de Pasta que já existe (modo adotar):
- "organiza essa pasta" / "já tenho uma pasta"
- "adota esse projeto" / "coloca o criador nessa pasta"

### Triggers de Estrutura:
- "onde coloco"
- "qual pasta"
- "como organizo"
- "estrutura de pastas"

---

## Ação ao Ativar

1. **LER:** `./AGENTE.md` (e `./FORMAS-E-REGRAS-DE-PASTAS.md` se o projeto não for de programação)
2. **PERGUNTAR:** tipo e local, e só o que faltar sobre o fluxo do trabalho (blocos de até 4 perguntas)
3. **ADAPTAR:** escolher a forma, passar cada pasta pelo teste e mostrar a árvore antes de criar
4. **ATUALIZAR:** memória geral após conclusão (só se o dono autorizar)

---

## Localização dos Arquivos

| Arquivo | Caminho |
|---------|---------|
| Regras do Agente | `./AGENTE.md` |
| Formas e regras de pastas | `./FORMAS-E-REGRAS-DE-PASTAS.md` |
| Memória Geral | `~/Documents/VSCODE/.memoria-geral.md` |
| Design System | `~/Documents/VSCODE/_design-system/MANUAL-DESIGN-UI-UX.md` |
| Pasta de Backups | `~/Documents/backups-de-projetos/` |
