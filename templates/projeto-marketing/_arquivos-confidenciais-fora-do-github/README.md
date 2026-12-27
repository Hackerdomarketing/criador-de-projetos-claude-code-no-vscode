# 🔒 Arquivos confidenciais (fora do GitHub)

**Tudo o que você colocar nesta pasta NÃO vai para o GitHub.** O `.gitignore` do projeto bloqueia o conteúdo dela automaticamente (só este README sobe). O gatilho `.claude/hooks/bloquear-envio-de-segredos.py` também barra qualquer tentativa de enviar estes arquivos.

## Coloque aqui

- Áudios e prints que o cliente mandou
- Planilhas de faturamento, comissões e dados financeiros
- Briefing com metas e segredos do negócio
- Dados pessoais reais (nome, CPF, e-mail, telefone) usados na pesquisa ou no avatar
- Senhas e acessos de contas de anúncio (Meta Ads, Google Ads), e-mail marketing e plataformas (Hotmart, Kiwify)
- Contratos, propostas e NDAs

## Por quê

Repositório privado **não é cofre**: o que sobe entra no histórico e pode ficar acessível para sempre. A regra é nunca versionar dado do cliente. Na dúvida, coloque o arquivo aqui dentro.

> Regras completas em `.claude/rules/seguranca-github.md`.
