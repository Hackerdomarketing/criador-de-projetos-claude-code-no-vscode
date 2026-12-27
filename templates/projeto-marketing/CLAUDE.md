# [NOME DO PROJETO] — instruções do projeto

@ARQUITETURA-MENTAL.md

## A regra de ouro deste projeto

**Antes de produzir, leia o `CONTEXT.md`. Depois de produzir, atualize o `CONTEXT.md`.** Com cliente
recorrente, leia os **dois**: o do cliente (raiz) **e** o da campanha em que vai trabalhar. O `CONTEXT.md` é
o mestre das decisões: outros arquivos apontam para ele, sem repetir.

O `CONTEXT.md` na raiz é o cérebro compartilhado: o que é o trabalho, como ele anda, as decisões
travadas e, numa campanha, o avatar, a estratégia e a oferta. O trabalho só sai profundo e coerente
quando todos partem da mesma verdade.

## Como o trabalho anda neste projeto

<!-- Preenchido pelo Criador de Projetos a partir da ficha do fluxo. -->

- **Forma:** [Campanha de um produto | Fábrica que se repete | Cliente recorrente | Produção de conteúdo contínua | Estudo ou pesquisa única]
- **Fluxo:** [o que entra] → [etapa 1] → [etapa 2] → ... → [o que sai]
- **Mapa de pastas:** seção "Como o trabalho anda" do `CONTEXT.md`. Grave só nas pastas do mapa. Se
  precisar de uma pasta nova, proponha o nome ao dono, crie e acrescente a linha no mapa.
- **Data nos nomes:** no fim do nome do arquivo (`AAAA-MM-DD`), nunca no nome da pasta. Exceção na
  Produção de conteúdo contínua: a data planejada de publicação vem no **começo** do nome
  (`AAAA-MM-DD-<titulo>`), e `postados/` se divide por mês (`AAAA-MM/`).

<!-- SÓ CAMPANHA: manter o bloco abaixo. Nas outras formas, apagar. -->
### Ordem das fases (campanha)

Pesquisa → avatar → estratégia → copy → auditoria da copy → tráfego e design → entrega.
Não pule etapas: a grande ideia, decidida na estratégia, é o briefing do copywriter, e pular a
estratégia é a causa número um de copy rasa. A auditoria vem depois da copy e antes do tráfego: confira preço, garantia, promessa, bônus, prazo e
claims proibidos contra o `CONTEXT.md` e grave `04-copy/auditoria-da-copy-<peca>-<produto>-rodada-N-AAAA-MM-DD.md`
com passou/não passou em cada item. "Não passou" segura a peça.
Atalhos legítimos: lead já muito consciente (reoferta) pode comprimir pesquisa e avatar; projeto só de
pesquisa roda a pesquisa e para; otimizar um funil que já existe começa pela auditoria.
<!-- FIM DO BLOCO SÓ CAMPANHA -->

## Backlog do projeto

Ao iniciar a sessão, leia o `BACKLOG.md` da raiz e liste ao dono **apenas os títulos** dos itens
pendentes. Depois pare: só informe, sem perguntar se deve começar e sem sugerir por onde começar. Se as
três seções estiverem vazias, não diga nada.

- **Nunca** escreva no `BACKLOG.md` sem autorização explícita do dono.
- **Nunca** execute um item dele por iniciativa própria.
- Toda anotação tem os **5 campos obrigatórios**: o quê, por quê/importância, como deve ser feito,
  detalhes importantes e onde no projeto. Se faltar informação, pergunte ao dono e explique por que
  aquela resposta importa. Não invente e não deixe em branco. Regras completas em
  `.claude/rules/backlog.md`.

## Gatilhos automáticos ativos

- **Antes de comandos Git** (gatilho do projeto `.claude/hooks/bloquear-envio-de-segredos.py`): barra o
  envio de `.env`, chaves e arquivos da pasta confidencial.

---

Projeto criado em [DATA-ATUAL].
