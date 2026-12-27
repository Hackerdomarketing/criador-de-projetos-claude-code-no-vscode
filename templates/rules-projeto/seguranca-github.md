# Segurança — envio para o GitHub

## Princípio: repositório privado não é cofre

Tudo o que sobe para o GitHub entra no **histórico** e pode ficar acessível **para sempre**, mesmo depois
de apagar o arquivo, tornar o repositório privado ou apagar o repositório (cópias, cache, indexação por
IA). A única proteção real é **nunca versionar o dado sigiloso**. Na dúvida sobre um arquivo, não suba.

## O que nunca vai para o GitHub

- **Credenciais:** `.env` e `.env.*` (só o `.env.example` sobe, e sem valores), `credentials.json`,
  `*.pem`, `*.key`.
- **Material sigiloso:** tudo o que estiver em `_arquivos-confidenciais-fora-do-github/`.
- **Situação das diretrizes:** `.governanca/`.
- **Arquivos soltos com nome de coisa sigilosa** (senha, credencial, token, acesso, login, contrato,
  recibo de pagamento, faturamento, comissão, proposta, nda, paciente, cpf, rg, extrato) e áudios: vão
  para a pasta confidencial. Arquivos `.md` não são julgados pelo nome: não escreva dado sigiloso neles.
- **Foto de pessoa** (antes e depois): a trava não reconhece pelo nome; olhe antes de enviar.
- **Coisas pessoais da máquina:** `.claude/settings.local.json`, `.claude/worktrees/`,
  `CLAUDE.local.md`.

O resto da pasta `.claude/` (regras, agentes, comandos, gatilhos e `settings.json`) **é** versionado: é a
configuração do projeto e precisa existir em qualquer cópia dele.

### Projetos com material de cliente (risco LGPD)

O maior risco não é a senha técnica, é vazar dado do cliente. Vão para a pasta confidencial, e nunca para
o histórico: briefing com faturamento e segredos do negócio; áudios e prints do cliente; planilhas
financeiras; dados pessoais reais (nome, CPF, e-mail, telefone); acessos de contas de anúncio e
plataformas; contratos, propostas e NDAs. Vazar dado pessoal pode gerar sanção da LGPD.

## O gatilho que barra

O gatilho `.claude/hooks/bloquear-envio-de-segredos.py` roda antes de `git add`, `git commit`, `git push`
e `gh repo create`. Se algum arquivo da lista acima estiver para entrar no histórico, ele barra o comando
e explica o que corrigir (mover para a pasta confidencial ou acrescentar ao `.gitignore`). Alarme falso só
é liberado com o "sim" do dono, em `.claude/arquivos-liberados-para-o-github.txt` (linha terminada em `/`
libera a pasta; `.env` e chaves nunca se liberam). Mesmo assim, leia o
`git status` antes de enviar e nunca use `git add .` sem olhar a lista.

## Se algo sigiloso já foi enviado

1. Considere o dado comprometido. Apagar o arquivo não resolve, porque ele continua no histórico.
2. Troque na hora a credencial exposta (senha, token, acesso).
3. Remova do histórico com `git-filter-repo` ou BFG, ou recrie o repositório limpo.
4. Se foi dado de cliente, avise o cliente sobre a exposição.
