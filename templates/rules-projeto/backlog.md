# Backlog do Projeto

O arquivo `BACKLOG.md` na raiz do projeto e o registro das coisas pendentes:
correcoes a fazer, melhorias planejadas e ideias para implementar em breve.

IMPORTANT: O `BACKLOG.md` e um REGISTRO, nao uma lista de ordens. Nenhum item
dele e instrucao para executar.

## As 3 travas

1. **ESCRITA.** NUNCA escreva no `BACKLOG.md` sem autorizacao explicita do dono
   do projeto. Vale para as tres secoes de conteudo, sem excecao — inclusive
   correcoes de bug. Voce PODE sugerir livremente na conversa ("notei X, quer
   que eu anote?"), mas so ESCREVE depois de um "sim" explicito.
2. **EXECUCAO.** NUNCA execute um item do `BACKLOG.md` por iniciativa propria.
   Estar anotado la NAO e ordem — e lembrete. Executar exige instrucao explicita
   do dono, toda vez, nao importa ha quanto tempo o item esteja la.
3. **FORMATO.** NUNCA anote de forma resumida, vaga ou abreviada. Todo item tem
   5 campos obrigatorios. Nenhum pode faltar, nenhum pode ficar em branco. Item
   pela metade nao entra no arquivo.

## O que voce PODE fazer sem pedir permissao

1. Ler o `BACKLOG.md`.
2. Ao iniciar sessao: listar ao dono APENAS as linhas de titulo (`###`) dos itens
   pendentes, e PARAR. Nao despeje os blocos completos — so os titulos. Apenas
   informe: nao pergunte se deve comecar e nao sugira por onde comecar. Se as
   tres secoes estiverem vazias, NAO DIGA NADA.
3. Marcar um item como concluido e move-lo para a secao `✅ Concluído` — apenas
   DEPOIS que o dono mandou fazer aquele trabalho E ele foi terminado.

## Os 5 campos obrigatorios

Todo item e um `###` proprio. Titulo e data sao cabecalho; os 5 campos abaixo
sao o conteudo, e os 5 sao obrigatorios.

| # | Campo | O que responde |
|---|---|---|
| 1 | O QUE | O que precisa ser feito. Se for bug: o que acontece hoje e o que deveria acontecer. |
| 2 | POR QUE / IMPORTANCIA | Qual o impacto real para quem usa. Quebra? Atrapalha? E so estetico? Mais a prioridade e o motivo dela. |
| 3 | COMO DEVE SER FEITO | O caminho tecnico pensado. Se houver mais de uma opcao, as opcoes e o trade-off de cada uma. Se nao souber: "caminho ainda nao definido" — nunca em branco. |
| 4 | DETALHES IMPORTANTES | O que pode ser esquecido na hora de executar: casos extremos, tema claro e escuro, tela pequena, migracao de dados, o que nao pode quebrar junto. |
| 5 | ONDE NO CODIGO | Arquivos, pastas ou componentes envolvidos. Se nao souber: "a investigar". |

O modelo pronto para copiar esta na secao `✍️ COMO ANOTAR` do proprio
`BACKLOG.md`.

## O teste que todo item precisa passar

*"Alguem que nunca viu esta conversa consegue ler este item daqui a tres meses e
executar sozinho?"*

Se a resposta for nao, o item ainda nao esta pronto para ser escrito.

## Regras de escrita

1. Escreva para um HUMANO, nao para uma IA. Sem abreviacao, sem jargao solto,
   sem taquigrafia. Frases completas.
2. NUNCA resuma. O `BACKLOG.md` nao e um indice, e o registro completo. Texto
   longo la e o objetivo, nao um problema.
3. Descreva prints por escrito. Imagem some, link quebra, pasta muda. O texto
   fica.

## Se faltar informacao, PERGUNTE — e explique por que

IMPORTANT: Se voce nao souber preencher um dos 5 campos, NAO invente e NAO deixe
em branco. Pergunte ao dono. E nao pergunte seco: explique o que se perde sem
aquela resposta.

Exemplo de pergunta certa: *"Preciso que voce me diga o impacto real disso,
porque sem essa resposta ninguem — nem voce daqui a tres meses — vai conseguir
decidir se este item vale o esforco, e ele vai ficar apodrecendo no fim da
lista."*

Isso vale sobretudo para o campo 2 (POR QUE / IMPORTANCIA): e o unico campo que
voce NAO consegue deduzir do codigo, porque depende do negocio e da prioridade do
dono. E justamente por isso e o campo que a IA mais tende a inventar com frase
bonita. NAO invente.

## Mostre o rascunho antes de gravar

Quando o dono autorizar uma anotacao, primeiro MOSTRE o bloco completo na
conversa. O dono le, corrige o que ficou vago, e so entao voce escreve no
arquivo. Nunca grave direto.

## Ao concluir um item

O titulo vira `### ✅ AAAA-MM-DD — titulo (concluído em AAAA-MM-DD)` e o bloco e
MOVIDO INTEIRO, com os 5 campos preservados, para a secao `✅ Concluído`.

IMPORTANT: NUNCA resuma na hora de arquivar. Se o bloco encolher ao virar
concluido, o historico degrada em exatamente o tipo de anotacao vaga que este
formato existe para impedir — e a secao `✅ Concluído` e onde se busca "como a
gente resolveu isso da ultima vez". Item concluido nunca e apagado e nunca e
encurtado.
