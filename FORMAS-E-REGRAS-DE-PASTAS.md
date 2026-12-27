# FORMAS E REGRAS DE PASTAS

Como o Criador de Projetos decide **quais pastas criar**: a partir de como o trabalho anda,
nunca copiando uma árvore pronta sem pensar.

Leia este arquivo **antes de propor qualquer árvore** de um projeto que não é de programação.
O modo software usa o mesmo princípio, com os detalhes técnicos no `AGENTE.md`
(seção "ESTRUTURA — MODO SOFTWARE").

---

## O princípio

1. **A árvore sai do fluxo do trabalho.** Primeiro se entende o que entra, por quais etapas
   passa, quem faz cada etapa e o que sai. Só então se desenham as pastas.
2. **Toda pasta precisa de alguém que grave nela.** Pasta sem quem grave é uma promessa vazia:
   confunde quem procura e faz a IA espalhar arquivos.
3. **As etapas ficam dentro do item que se repete.** Num negócio que entrega vários eventos, as
   etapas (briefing → produção → resultado) vivem dentro de cada evento, e não na raiz. As etapas
   só ficam na raiz quando o projeto inteiro é **um item só**, como a campanha de um produto.
4. **O padrão vem dos nomes, e não de pastas vazias.** Projetos parecidos usam os mesmos nomes. Isso
   já garante a organização sem criar nada que não será usado.

> **De onde vem isso.** A análise dos 9 modelos de pastas por tipo de negócio do autor
> (`criador-pastas-modelo-negocios`) mostrou que nenhum deles coloca etapas na raiz: elas ficam dentro
> de cada evento, cliente ou projeto. Arquivos públicos ([plano de classificação] da Tasmânia, 2026),
> o método PARA (Tiago Forte), o ShotGrid (estúdios de cinema) e o Cookiecutter (modelos de projeto
> de dados) chegam na mesma regra: a estrutura sai das atividades reais, e pastas vazias que talvez
> nunca sejam usadas devem ser evitadas. Grau de certeza: forte.

---

## Passo 1 — Montar a ficha do fluxo

Preencha a ficha com o que a pessoa já disse na conversa. **Deduzir ou perguntar:** o que der para
deduzir com segurança, deduza e mostre na proposta (Passo 5) para o dono confirmar. Pergunte **antes**
de propor só o que muda a forma ou a árvore. Perguntas que não mudam as pastas (prazo, preço) podem ir
no fim da própria proposta. Pergunte em lotes de **no máximo 4 perguntas**, em linguagem simples.

| Pergunta | Por que importa | Como deduzir sem perguntar |
|---|---|---|
| **O que entra, e quem coloca?** | Se uma pessoa solta arquivos fora da conversa, precisa de caixa de entrada | "vou mandar as transcrições", "o cliente manda os áudios" |
| **Acontece uma vez ou se repete para muitos itens?** | Decide a forma inteira (Passo 2) | "analisar VSLs" (muitas), "o funil do produto X" (uma) |
| **Quais são as etapas, e o que cada uma grava?** | Etapa que não grava nada não ganha pasta | Prompts, agentes ou passos que a pessoa descreveu |
| **Quem faz cada etapa?** (a pessoa, um agente, um prompt, o cliente) | Separa o que muda de dono | "três agentes", "eu reviso", "o cliente aprova" |
| **O que sai no fim, e para quem?** | Só existe pasta de entregáveis se alguém de fora recebe | "entregar pro cliente", "uso eu mesmo" |
| **Projeto próprio, um cliente ou vários?** | Vários clientes = cliente no topo | Nome de cliente no pedido |
| **Existe material fixo** (prompts originais, exemplos, manual)? | Vira pasta só de consulta | "tenho os prompts", "a coleção de VSLs do fulano" |
| **Existe material sigiloso?** | A proteção precisa existir antes do primeiro arquivo | Cliente real, faturamento, áudios, dados pessoais |

**Ficha do fluxo** (preencher internamente, e depois usar no `CONTEXT.md`):

```
Forma provável:
O que entra / quem coloca / formato:
Repete? (uma vez | muitos itens — qual é o item?)
Etapas:  1. [nome] — [quem faz] — [o que grava, com o padrão do nome do arquivo]
         2. ...
O que sai / para quem:
Dono: (projeto próprio | um cliente | vários clientes)
Material fixo:
Material sigiloso:
```

---

## Passo 2 — Escolher a forma

O catálogo abaixo é **guia, e não molde**. As formas se combinam: a forma maior define a raiz, e a
outra entra dentro de cada item.

### Forma A — Campanha de um produto

**Sinais:** um produto ou uma oferta, com começo e fim. Entrega peças como VSL, página, e-mails e
anúncios. A campanha acontece uma vez, mas **várias peças do mesmo tipo** (vários anúncios, vários
e-mails) contam como repetição: se as diretrizes forem instaladas, aplique **só o mínimo**: contrato
curto, um portão (o checklist da auditoria) e recibo. O resto é marcado `nao-se-aplica` com o "sim" do
dono, e o relatório para de cobrar o que está `nao-se-aplica`. **Desempate com a Forma E:** se ainda não existe produto nem oferta e o que sai é um relatório
para decidir algo, a forma é E (Estudo). O atalho "projeto só de pesquisa" da Forma A vale quando a
pesquisa é a primeira fase de uma campanha que vai continuar.
**Raiz:** as fases, numeradas, mas só as que existem. Dentro de `04-copy/`, só as peças pedidas.

```
00-briefing/
01-pesquisa/
02-avatar/
03-estrategia/
04-copy/
05-anuncios-e-design/     ← só se houver anúncios, criativos ou design visual (inclusive o visual de páginas)
99-entregaveis/           ← só se alguém de fora recebe (cliente)
```
O modelo base com os READMEs de cada fase está em `templates/projeto-marketing/`. Texto e visual da
mesma página não são "a mesma coisa em dois lugares": o texto vai em `04-copy/`, o visual em
`05-anuncios-e-design/`.
Ordem das fases: pesquisa antes de avatar, avatar antes de estratégia e estratégia antes de copy. Há
uma auditoria da copy antes do tráfego, com checklist e resultado gravado (ver "Auditoria da copy"). Atalhos legítimos: um projeto só de pesquisa roda a fase 1 e
para; a otimização de um funil que já existe começa pela auditoria.

### Forma B — Fábrica que se repete

**Sinais:** o mesmo processo roda muitas vezes. Cada item novo (uma VSL, um criativo, um anúncio)
passa pelas mesmas etapas, quase sempre feitas por agentes ou prompts.
**Raiz:** a caixa de entrada mais as **coleções**, com uma pasta por item. As etapas viram
**arquivos numerados** dentro do item.

```
01-vsls-para-analisar/                         ← caixa de entrada: a pessoa solta os arquivos
02-vsls-campeas-analisadas/
    <nome-da-vsl>/
        <nome-da-vsl>-1-texto-original-<AAAA-MM-DD>.md
        <nome-da-vsl>-2-desconstrucao-<AAAA-MM-DD>.md
        <nome-da-vsl>-3-extracao-neuropsicologica-<AAAA-MM-DD>.md
03-vsls-novas-modeladas/                       ← existe no fluxo, então é criada já
    <produto-novo>-no-molde-de-<nome-da-vsl>/
        <produto-novo>-1-briefing-<AAAA-MM-DD>.md  ← dados do produto novo ficam dentro do item
prompts-originais/                             ← material fixo, nunca alterado
```
O arquivo que chega na caixa de entrada é **movido** para a pasta do item como
`<item>-0-recebido-<AAAA-MM-DD>.<extensão>`; se chegou só um link, ele vira
`<item>-0-link-<AAAA-MM-DD>.md`. A caixa de entrada mostra só o que ainda falta processar.
**Quando mover:** o conferidor emite o recibo e **só então** move o arquivo da caixa de entrada.
**Regras da fábrica:**
- Caixa de entrada: o conferidor emite o recibo e **só então** move o arquivo para fora dela; até lá o
  arquivo fica na caixa, com a situação no nome (`<nome>-em-andamento.<extensão>`). Sem diretrizes
  instaladas (não há conferidor), mova ao criar a pasta do item.
- `prompts-originais/` nunca é alterada. A regra que vira contrato de qualidade fica em
  `contrato-do-resultado.md`, na raiz.
- Dois arquivos da mesma etapa: vale o da rodada registrada no recibo.
- Arquivo vazio não passa: o conferidor das diretrizes exige tamanho mínimo e as seções obrigatórias.

Se uma coleção passar de uns 15 itens, agrupe por autor, nicho ou ano, nesta ordem de preferência.
Esse agrupamento é tirado dos itens reais e nunca é criado antes.

### Forma C — Cliente recorrente

**Sinais:** um cliente (ou vários) com trabalhos que se sucedem ao longo do tempo.
**Raiz:** o cliente. Cada trabalho é uma **Forma A** dentro dele.

```
clientes/
    <nome-do-cliente>/
        _arquivos-confidenciais-fora-do-github/
        material-fixo-do-cliente/           ← marca, depoimentos, provas (nunca senhas)
        <nome-do-trabalho>/                 ← ex.: black-friday-harmonizacao-facial/, com as fases dentro
            CONTEXT.md                      ← as seções "SÓ CAMPANHA" deste trabalho
```
Se o projeto inteiro for de um cliente só, a raiz já é o cliente e os trabalhos ficam direto nela.
- **Diretrizes:** `.governanca/`, `ferramentas-de-verificacao/` e `contrato-do-resultado.md` ficam na
  **raiz do cliente**; cada campanha é um item, e os recibos dela ficam junto do que foi conferido.
- **Nova campanha num cliente que já existe:** (1) leia o `CONTEXT.md` do cliente; (2) pergunte só o que
  é desta campanha; (3) confirme o nome; (4) crie `clientes/<cliente>/<nome-da-campanha>/` (ou direto na
  raiz, se o projeto é de um cliente só) com `CONTEXT.md` próprio (seções "SÓ CAMPANHA") e só as fases que
  passarem no teste; (5) acrescente a linha no mapa do `CONTEXT.md` do cliente. **Antes de tudo, confira a
  base** (`CONTEXT.md`, `CLAUDE.md`, `.gitignore`, trava, `BACKLOG.md`): complete o que falta, sem
  sobrescrever nem recriar o que há, e rode a busca de arquivos sigilosos (AGENTE.md).
- **Pasta do ano** (`<cliente>/AAAA/`): se o dono já usa, é uma exceção aceita à regra "data não vira nome
  de pasta", sem renomear nem reorganizar. Só crie a campanha nova dentro dela se ali houver só campanhas;
  se houver outras coisas misturadas, pergunte ao dono onde criar. Não crie pasta de ano nova por conta própria.
- **Profundidade:** aqui cabem 4 níveis (cliente / campanha / fase / arquivo), e 5 quando há a pasta do
  ano (cliente / ano / campanha / fase / arquivo). É a exceção aceita.
- **Dois níveis de CONTEXT.md:** o da raiz guarda o que vale para o cliente inteiro (quem é, tom,
  decisões travadas, mapa). Cada trabalho tem o seu, com produto, oferta, avatar e estratégia daquele trabalho.
- **Material fixo do cliente** é só o que é público ou autorizado (manual da marca, logotipos,
  depoimentos já liberados). Foto de paciente, dado pessoal ou depoimento sem autorização vai para a
  pasta confidencial.
- O próximo trabalho **não** nasce antes de ter nome: fica em "pastas que podem surgir" com o padrão
  `<nome-do-trabalho>/`.

### Forma D — Produção de conteúdo contínua

**Sinais:** posts, reels e vídeos produzidos sem parar.
**Raiz:** o formato e depois o estado. Pastas de estado **só quando o arquivo muda de mãos** (pessoas ou
agentes diferentes cuidam de cada estado), porque aí mover o arquivo é o aviso. Se a mesma pessoa ou a
IA faz tudo, a situação vai no nome do arquivo. O nível de formato (`reels/`, `videos/`) é omitido quando
só existe um tipo.

```
reels/
    brutos/       2026-12-28-1-tres-erros-no-anuncio-roteiro.md
                  2026-12-28-1-tres-erros-no-anuncio-legenda.md
    editados/     2026-12-27-1-agenda-vazia-roteiro.md
                  2026-12-27-1-agenda-vazia-legenda.md
    postados/
        2026-12/  2026-12-20-2-preco-da-consulta-roteiro.md
                  2026-12-20-2-preco-da-consulta-legenda.md
recibos-2026-12.md
```
- **Nome:** uma data só, a **data planejada de publicação**, no começo:
  `AAAA-MM-DD-<numero-ou-titulo>`. Três reels no mesmo dia: `-1-`, `-2-`, `-3-`.
- **Roteiro e legenda:** no mesmo arquivo do conteúdo, ou ao lado, com o **mesmo nome-base** e o final
  `-roteiro.md` / `-legenda.md`. Os arquivos do mesmo conteúdo andam juntos.
- **`postados/` por mês** (`AAAA-MM/`): exceção à regra "data não vai em nome de pasta", só para arquivo
  morto ou postados que acumulam uns 90 itens por mês.
- **Aqui não há uma pasta por item** (exceção à Forma B), e os recibos vão num registro mensal
  `recibos-AAAA-MM.md`.
- **Vídeo não vai para o GitHub** (o `.gitignore` ignora `.mp4` e `.mov`). As etapas do vídeo (bruto,
  editado, postado) ficam no Drive (ou outra nuvem), com o **mesmo nome-base** dos textos. Pergunte ao
  dono qual pasta o editor usa e registre o link no `CONTEXT.md` (campo "Pasta dos vídeos na nuvem").

### Forma E — Estudo ou pesquisa única

**Sinais:** juntar fontes, analisar e concluir uma vez.

```
01-fontes-coletadas/        ← o original nunca é alterado
    <tipo-de-fonte>/        ← uma subpasta por tipo de fonte, se houver mais de um (ex.: concorrentes/, anuncios-que-estao-rodando/)
02-analises/
relatorio-<tema>-<AAAA-MM-DD>.md
```
Se a própria IA coleta as fontes, não há caixa de entrada: ela grava direto em `01-fontes-coletadas/`.
A caixa de entrada só existe se o dono for soltar material em lote.

### Combinações comuns

- **Fábrica + campanha:** a fábrica analisa as VSLs campeãs e, para cada produto novo, nasce uma
  pasta-item na coleção de modeladas. A raiz segue a Forma B.
- **Cliente recorrente + fábrica:** cada cliente tem a sua fábrica dentro da própria pasta. Isso só
  vale quando os materiais de clientes diferentes não podem se misturar (sigilo).

---

## Auditoria da copy (um portão, com resultado gravado)

Antes do tráfego, confira cada peça contra o `CONTEXT.md`: **preço, garantia, promessa, bônus, prazo e
claims proibidos**. Grave em `04-copy/auditoria-da-copy-<peca>-<produto>-rodada-N-AAAA-MM-DD.md`, com
`passou` ou `não passou` em cada item e o motivo. Um "não passou" segura a peça; a peça corrigida ganha a
rodada seguinte. Quando as diretrizes forem instaladas, **este checklist é o portão delas**: o conferidor
calcula o hash [a "impressão digital" do arquivo] da peça, e o tamanho mínimo e as seções obrigatórias
fazem parte do **mesmo portão** (não crie um segundo).

## Passo 3 — Aplicar as regras de decisão

1. **Uma vez só:** as etapas viram pastas numeradas na raiz (Forma A).
   **Muitos itens:** uma coleção por tipo de item, uma pasta por item, e etapas como arquivos
   numerados `1-`, `2-`, `3-` dentro do item (Forma B).
2. **Chega material em lote, solto por uma pessoa:** cria-se uma caixa de entrada na raiz, com um
   `LEIA-ME.md` (no lugar do README) dizendo o que soltar ali e o que acontece depois. O nome diz o que
   entra: `vsls-para-analisar/`, `criativos-para-analisar/`. **Nunca** chame de `backlog`, `inbox`,
   `entrada` ou qualquer nome parecido com o `BACKLOG.md` (que é a lista de pendências do projeto). Ao
   processar, o arquivo é **movido** da caixa para a pasta do item (nunca copiado): o conferidor emite o
   recibo e **só então** move o arquivo.
3. **Mais de um tipo de item:** uma coleção para cada tipo.
4. **Material fixo:** uma pasta só de consulta, como `prompts-originais/`, em que o original nunca é
   alterado. As adaptações vão para outro lugar.
5. **Material sigiloso:** a pasta `_arquivos-confidenciais-fora-do-github/` nasce no começo, bloqueada
   no `.gitignore` (em qualquer profundidade). Projeto de cliente sempre tem. Projeto próprio só tem se
   houver algo sigiloso. **Dado pessoal identificável** (nome, foto, telefone), mesmo que público, conta
   como sigiloso: o original vai para a pasta confidencial e as pastas de trabalho recebem só a versão
   sem identificação. Transcrição bruta de áudio do cliente também vai para a confidencial; o briefing
   recebe um resumo limpo.
6. **Situação do trabalho** (rascunho, aprovado, publicado) vira pasta **só** quando alguém
   realmente move os arquivos entre elas. Caso contrário, a situação vai no nome do arquivo.
7. **Data:** vai no nome do arquivo (`AAAA-MM-DD`, no fim do nome), nunca em pasta de data
   (`2026-11/`). Pasta de data espalha o mesmo item por vários dias. Exceções: a Forma D (data no começo
   do nome e `postados/AAAA-MM/`); e o ano, que pode fazer parte do
   **nome de uma edição** que se repete (`black-friday-2026-harmonizacao-facial/`), porque aí é o nome do
   trabalho, e não uma pasta para organizar por data; e a pasta `<cliente>/AAAA/` que o dono já usa num
   cliente recorrente.
   **Recibos:** nunca uma pasta por rodada. Um arquivo por rodada, com o número no nome, junto do item
   (`<item>-recibo-rodada-2-AAAA-MM-DD.md`), ou um registro mensal `recibos-AAAA-MM.md` quando há muitos
   itens.
8. **Cada coisa em um lugar só.** Se o mesmo conteúdo tem dois lugares válidos, um deles está errado.
   Repetir a mesma estrutura dentro de cada item (cada campanha com as suas fases) é esperado: cada item
   é completo em si.
9. **Numeração** só onde existe ordem real: as fases de uma campanha, ou a ordem
   entrada → análise → modelagem de uma fábrica. Pasta sem ordem (material fixo) não leva número.
10. **Nomes completos**, sem abreviação, sempre em **minúsculas com hífens**, passando no teste "uma
    pessoa sem contexto entende o que tem dentro sem abrir?". Siglas do dono valem, e são as mesmas da
    skill de Nomenclatura: `vsl`, `vsls`, `cta` e `ads` **dentro de nome próprio do método dele**, além
    das que o dono registrar no `CONTEXT.md`. Títulos vão por extenso ("Dra." → `doutora`). Proibidos em
    pasta **e** arquivo: `novo`, `final`, `copia`, `ok`, `temp`, `misc`, `diversos`, `outros`, `geral` e
    semelhantes. Proibidos como nome de pasta: `backlog`, `ads`, `docs`.
    `aprovado` pode aparecer como **situação
    no nome do arquivo** (`vsl-<produto>-aprovado-AAAA-MM-DD.md`), nunca como nome de pasta.
11. **Pastas que uma ferramenta cria sozinha** (`.claude/agents/`, `.claude/skills/`) não são criadas
    vazias. Elas ficam registradas no mapa, e a ferramenta (Agent Forge, criador de comando) cria na
    hora.

12. **Área e fluxo:** dentro de um projeto, vale a árvore do fluxo desta página; a skill de
    Nomenclatura só decide os nomes. Pasta de área (`conteudo/`, `eventos/`, `produtos/`) só quando o
    projeto tem várias áreas.

---

## Passo 4 — O teste de cada pasta

Antes de pôr uma pasta na proposta, responda três perguntas:

1. **Quem grava nela?** (a pessoa, qual agente, qual comando, o cliente)
2. **Qual etapa do fluxo a enche?**
3. **Qual é o primeiro arquivo previsto?** (o nome, seguindo o padrão)

- **As três respondidas → a pasta nasce agora**, mesmo que só vá ser usada mais tarde. Exemplo:
  `03-vsls-novas-modeladas/` existe no fluxo descrito, então nasce. Decisão do autor, 2026-11-02: criar
  tudo que tem uso certo.
- **Falta uma resposta → a pasta não nasce.** Se ela *pode* surgir um dia (por exemplo, "talvez
  anúncios depois"), fica no mapa como **"pasta que pode surgir"**, com o nome já combinado (ou o
  padrão do nome, quando ele depende do item, como `<nome-do-trabalho>/`) e o gatilho que a cria.
- **A pasta de cada item** (uma VSL, um trabalho) nasce quando o item chega, e não na criação do
  projeto: o que nasce agora é a coleção que vai recebê-los.

---

## Passo 5 — Mostrar a proposta e esperar o "sim"

Mostre em linguagem simples, sem jargão. Formato:

```
Entendi que o trabalho anda assim: [o fluxo em uma frase].
Por isso a forma é [Forma X — nome], e não o modelo padrão de [qual], porque [motivo].

Pasta reservada, que só nasce se um dia você instalar as travas de conferência: .governanca/,
ferramentas-de-verificacao/ e contrato-do-resultado.md.

Sempre vêm junto (a base de todo projeto): o caderno central do projeto (CONTEXT.md), as instruções
do Claude, a lista de pendências, a lista do que nunca vai para o GitHub e a
trava que barra senhas e arquivos sigilosos.

Pastas que vou criar:
• 01-vsls-para-analisar — você solta aqui os arquivos das VSLs; o /hackear-vsl lê daqui. Em uso desde já.
• 02-vsls-campeas-analisadas — uma pasta por VSL; os agentes gravam aqui as duas análises. Em uso na 1ª análise.
• ...

Pastas que podem surgir depois (não vou criar agora):
• 05-anuncios-e-design — se um dia houver anúncios.

O que mudou em relação ao modelo base: [lista curta e o porquê].
Posso criar assim?
```

Só crie depois do "sim". Se a pessoa ajustar, refaça a proposta.

---

## Pastas reservadas (entram no mapa desde o começo)

Todo mapa de pastas traz estas três em "pastas que podem surgir", com o gatilho **"quando instalar as
diretrizes"** (skill `arquitetura-de-diretrizes-de-projetos-de-ia`). O Criador não as cria.

| Nome | Para quê |
|---|---|
| `.governanca/` | situação das diretrizes (fica fora do GitHub) |
| `ferramentas-de-verificacao/` | os conferidores e, se o projeto ainda não tem um comando único (`make`, script do `npm`), o `conferir_e_entregar.py` |
| `contrato-do-resultado.md` (na raiz) | o contrato: o que o resultado precisa ter |

## Passo 6 — Registrar o mapa no projeto

1. No `CONTEXT.md`, preencha a seção **"Como o trabalho anda"** com a ficha do fluxo, a tabela de
   etapas e o **mapa de pastas** (pasta | o que vai dentro | quem grava | em qual etapa | quando
   começa a ser usada), mais as "pastas que podem surgir".
2. Cada pasta criada recebe um `README.md` neste formato (é ele também que faz o Git guardar a pasta
   enquanto ela está vazia). Nas pastas que vêm do modelo de campanha, ajuste o "Quem grava" e o "Em
   qual etapa" ao fluxo real deste projeto (o agente ou o comando de verdade, e não "a IA ou o dono"):

```markdown
# [Nome da pasta em português legível]

**O que vai aqui:** [descrição]
**Quem grava:** [pessoa | agente X | comando /Y | cliente]
**Em qual etapa:** [etapa N do fluxo — nome]
**Primeiro arquivo esperado:** `[exemplo-de-nome-AAAA-MM-DD.md]`
**Padrão dos nomes:** `[<item>-<numero-da-etapa>-<o-que-e>-<AAAA-MM-DD>.md]`
```

   A caixa de entrada recebe **só** um `LEIA-ME.md` (no lugar do README), que diz o que soltar ali,
   quais formatos são aceitos e o que acontece depois.
3. No `CLAUDE.md` do projeto, preencha o bloco **"Como o trabalho anda neste projeto"** com a forma e o
   fluxo em poucas linhas, apontando para o mapa do `CONTEXT.md`.

### Depois que o projeto existe

- A IA grava **só nas pastas do mapa**. Se precisar de uma pasta nova, ela propõe o nome ao dono,
  cria a pasta e acrescenta uma linha no mapa.
- Se o fluxo mudar (uma etapa nova, um agente novo), atualize o mapa antes de criar pastas.

---

## O que NÃO fazer (lições dos 9 modelos de negócio)

A extensão `criador-pastas-modelo-negocios` cria de 172 a 333 pastas por empresa, e de 73% a 81%
delas nascem vazias. Serve para o Google Drive de uma empresa inteira. Num projeto do Claude Code,
estes hábitos dela atrapalham:

| Hábito | Por que atrapalha | Em vez disso |
|---|---|---|
| Criar tudo vazio, de uma vez | Ninguém sabe onde gravar, e a IA espalha | Teste de cada pasta |
| Quantidade de subpastas decidida por simetria (sempre 4 ou 5) | Pasta que existe para "fechar a conta" | Uma pasta por necessidade real |
| A mesma coisa em dois lugares (`TRÁFEGO PAGO` aparece duas vezes, `CONTRATOS` aparece em 6 lugares) | Dois lugares válidos fazem a IA espalhar | Regra 8 |
| Criar ao pé da letra os marcadores `[NOME DO CLIENTE 1]` e `CLIENTE A/B/C` | Pasta com nome de exemplo | A pasta do item nasce quando o item chega |
| Criar tempo futuro (`JANEIRO … DEZEMBRO`) | Doze pastas vazias por cliente | A data vai no nome do arquivo |
| Pastas de situação sem ninguém que mova os arquivos | Os arquivos ficam no lugar errado | Regra 6 |
| Organizar o projeto como os departamentos de uma empresa | Um projeto é um fluxo de trabalho, e não uma empresa | Passos 1 e 2 |

**O que vale aproveitar dela:** numerar as etapas quando a ordem é real, uma pasta por item que se
repete, e separar o material fixo do trabalho em andamento.

---

## Exemplos resolvidos

**"Quero um projeto para analisar VSLs campeãs: eu mando as transcrições, três agentes desconstroem,
extraem o avatar e às vezes modelam uma VSL nova para outro produto."**
- Muitos itens → **Forma B**.
- Chega em lote → `01-vsls-para-analisar/`.
- Duas coleções: `02-vsls-campeas-analisadas/` e `03-vsls-novas-modeladas/` (a modelagem existe no
  fluxo, então nasce já).
- Material fixo → `prompts-originais/`.
- Projeto próprio, sem material sigiloso → sem pasta confidencial.
- `.claude/agents/` e `.claude/skills/` ficam no mapa, para o Agent Forge criar.
- Não nascem: briefing, avatar, estratégia, anúncios, entregáveis.

**"Cria o funil do cliente Otávio: VSL, página e e-mails."**
- Um produto, uma vez → **Forma A**.
- Nascem: `_arquivos-confidenciais-fora-do-github/`, `00-briefing/`, `01-pesquisa/`, `02-avatar/`,
  `03-estrategia/`, `04-copy/` e `99-entregaveis/` (o cliente recebe).
- `05-anuncios-e-design/` fica como "pasta que pode surgir", porque não há anúncios no pedido.

**"Atendo a clínica da Dra. Ana todo mês com campanhas diferentes."**
- **Forma C** com cliente único: a raiz é a clínica, com a pasta confidencial, o material fixo do
  cliente e uma pasta por campanha.
- Cada campanha recebe as fases da Forma A que forem usadas.
