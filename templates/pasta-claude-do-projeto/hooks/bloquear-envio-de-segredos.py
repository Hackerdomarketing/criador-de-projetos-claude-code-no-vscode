#!/usr/bin/env python3
"""Gatilho do projeto (antes de cada comando de terminal). Funciona no Mac, Windows e Linux.

Barra `git add`, `git commit`, `git push` e `gh repo create` quando algum arquivo
sigiloso estiver para entrar no histórico do Git:
  - `.env` e variações (menos o `.env.example`), `credentials.json`, `*.pem`, `*.key`;
  - qualquer arquivo da pasta `_arquivos-confidenciais-fora-do-github/` (menos o README);
  - arquivos com nome de coisa sigilosa (senha, password, credencial, token, acesso, login,
    contrato, recibo, pagamento, faturamento, comissão, proposta, nda, paciente, cpf, rg,
    extrato) e áudios soltos (.mp3, .wav, .m4a...).

Arquivos `.md` são o trabalho escrito (copy, roteiro, contrato do resultado, recibo) e NÃO são
julgados pelo nome, só se estiverem na pasta confidencial. Foto de pessoa (antes e depois) não se
descobre pelo nome: precisa de olho humano.

Falso positivo confirmado pelo DONO: escrever o caminho do arquivo (um por linha) em
`.claude/arquivos-liberados-para-o-github.txt`. Linha terminada em `/` libera a pasta inteira.
A lista nunca libera `.env`, `*.pem`, `*.key`, `credentials.json` nem a pasta confidencial.

Uso direto, para procurar sigilosos numa pasta (com ou sem Git):
    python3 bloquear-envio-de-segredos.py --listar <pasta>

Instalado pelo Criador de Projetos. Saída 2 = comando barrado; o motivo vai para a IA.
Em qualquer erro inesperado, deixa passar (nunca trava o trabalho por defeito próprio).
"""
import json
import os
import re
import subprocess
import sys
import unicodedata

COMANDOS_VIGIADOS = re.compile(
    r"\bgit\b(?:\s+-[Cc]\s+(?:\"[^\"]*\"|'[^']*'|\S+))*\s+(?:add|commit|push)\b|\bgh\s+repo\s+create\b"
)
PASTAS_SIGILOSAS = ("_arquivos-confidenciais-fora-do-github", "_confidencial-cliente")
ENV_PERMITIDOS = {".env.example", ".env.sample", ".env.template"}
LISTA_DE_LIBERADOS = ".claude/arquivos-liberados-para-o-github.txt"

PALAVRAS_SIGILOSAS = {
    "senha", "senhas", "password", "passwords", "credencial", "credenciais", "credential",
    "credentials", "token", "tokens", "contrato", "contratos", "recibo", "recibos",
    "pagamento", "pagamentos", "cpf", "rg", "extrato", "extratos",
    "acesso", "acessos", "login", "logins", "faturamento", "faturamentos", "comissao", "comissoes",
    "proposta", "propostas", "nda", "ndas", "paciente", "pacientes",
}
AUDIOS = {".mp3", ".wav", ".m4a", ".ogg", ".opus", ".aac"}
# Código-fonte e páginas não são julgados pelo nome (`pagamento.py`, `design-tokens.css`).
EXTENSOES_DE_CODIGO = {
    ".py", ".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".css", ".scss", ".html", ".vue",
    ".svelte", ".astro", ".sql", ".go", ".rb", ".php", ".java", ".kt", ".swift", ".rs",
    ".c", ".h", ".cpp", ".cs", ".sh", ".ps1",
}
PASTAS_DE_CODIGO = {"src", "app", "lib", "tests", "extension", "supabase", "node_modules"}
PASTAS_DE_MIDIA_DE_SOFTWARE = {"public", "assets", "static", "extension", "src"}
PASTAS_SEM_JULGAMENTO_POR_NOME = {"ferramentas-de-verificacao", ".claude"}
# Arquivos das diretrizes em outros formatos (os `.md` já não são julgados pelo nome).
NOMES_DAS_DIRETRIZES = re.compile(
    r"^contrato-do-resultado[a-z0-9-]*\.(?:json|ya?ml)$"
    r"|^(?:[a-z0-9-]+-)?recibo-rodada-\d+[a-z0-9-]*\.json$"
    r"|^recibos-\d{4}-\d{2}\.json$"
)
IMAGENS = {".png", ".jpg", ".jpeg", ".heic", ".webp"}


def palavras_do_nome(nome):
    nome = re.sub(r"([a-z])([A-Z])", r"\1 \2", nome)
    sem_acento = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode()
    return set(re.split(r"[^a-z]+", sem_acento.lower()))


def motivo_que_nunca_se_libera(caminho):
    """Segredos que a lista de liberados não alcança."""
    partes = caminho.replace("\\", "/").split("/")
    nome, pastas = partes[-1], partes[:-1]
    minusculo = nome.lower()
    if any(pasta in PASTAS_SIGILOSAS for pasta in pastas):
        return None if nome == "README.md" else "está na pasta confidencial"
    if minusculo == ".env" or (minusculo.startswith(".env.") and minusculo not in ENV_PERMITIDOS):
        return "arquivo de variáveis secretas"
    if minusculo == "credentials.json" or minusculo.endswith((".pem", ".key")):
        return "chave ou credencial"
    return None


def motivo_do_sigilo(caminho, liberados=()):
    """Devolve por que o arquivo é sigiloso, ou None se ele pode subir."""
    motivo = motivo_que_nunca_se_libera(caminho)
    if motivo:
        return motivo
    caminho = caminho.replace("\\", "/")
    for linha in liberados:
        if caminho == linha or (linha.endswith("/") and caminho.startswith(linha)):
            return None
    partes = caminho.split("/")
    nome, pastas = partes[-1], partes[:-1]
    minusculo = nome.lower()
    if any(pasta in PASTAS_SIGILOSAS for pasta in pastas):
        return None
    if minusculo in ("readme.md", "leia-me.md") or PASTAS_SEM_JULGAMENTO_POR_NOME & set(pastas):
        return None
    if NOMES_DAS_DIRETRIZES.match(minusculo):
        return None
    base, extensao = os.path.splitext(nome)
    extensao = extensao.lower()
    if extensao in AUDIOS:
        if PASTAS_DE_MIDIA_DE_SOFTWARE & set(pastas):
            return None
        return "áudio solto no projeto (pode ser gravação de reunião ou de cliente)"
    if extensao == ".md" or extensao in EXTENSOES_DE_CODIGO:
        return None
    encontradas = palavras_do_nome(base) & PALAVRAS_SIGILOSAS
    if not PASTAS_DE_CODIGO & set(pastas):
        for pasta in pastas:
            encontradas |= palavras_do_nome(pasta) & PALAVRAS_SIGILOSAS
    if encontradas:
        return f"o nome fala em {', '.join(sorted(encontradas))}"
    return None


def git(pasta, *argumentos):
    resultado = subprocess.run(
        ["git", "-C", pasta, "-c", "core.quotepath=false", *argumentos],
        capture_output=True, encoding="utf-8", errors="replace", timeout=10,
    )
    if resultado.returncode != 0:
        return []
    return [linha.strip() for linha in resultado.stdout.splitlines() if linha.strip()]


def arquivos_que_entrariam_no_historico(pasta, comando):
    candidatos = set()
    # O que um `git add -A` colocaria (já respeita o .gitignore)
    for linha in git(pasta, "add", "--dry-run", "-A"):
        if linha.startswith("add '") and linha.endswith("'"):
            candidatos.add(linha[5:-1])
    # O que já está separado para o próximo commit
    candidatos.update(git(pasta, "diff", "--cached", "--name-only", "--diff-filter=d"))
    # Envio para o GitHub: tudo o que já está no histórico
    if re.search(r"\bpush\b|\bgh\s+repo\s+create\b", comando):
        candidatos.update(git(pasta, "ls-files"))
    # `git add -f` força arquivos ignorados: confere os nomes citados no próprio comando
    if re.search(r"\badd\b[^;&|]*\s(-f|--force)\b", comando):
        for palavra in re.split(r"\s+", comando):
            palavra = palavra.strip("'\"")
            if palavra and not palavra.startswith("-") and os.path.isfile(os.path.join(pasta, palavra)):
                candidatos.add(palavra)
    return candidatos


def liberados_pelo_dono(pasta):
    try:
        with open(os.path.join(pasta, *LISTA_DE_LIBERADOS.split("/")), encoding="utf-8") as arquivo:
            linhas = (linha.strip().replace("\\", "/") for linha in arquivo)
            return {linha[2:] if linha.startswith("./") else linha
                    for linha in linhas if linha and not linha.startswith("#")}
    except (OSError, UnicodeError):
        return set()


def listar_sigilosos_da_pasta(pasta):
    """Para o modo adotar e a criação: olha os arquivos do disco, com ou sem Git."""
    liberados = liberados_pelo_dono(pasta)
    achados = imagens = 0
    for raiz, subpastas, arquivos in os.walk(pasta):
        subpastas[:] = [s for s in subpastas if s not in (".git", "node_modules", *PASTAS_SIGILOSAS)]
        for nome in arquivos:
            caminho = os.path.relpath(os.path.join(raiz, nome), pasta).replace(os.sep, "/")
            imagens += os.path.splitext(nome)[1].lower() in IMAGENS
            motivo = motivo_do_sigilo(caminho, liberados)
            if motivo:
                print(f"{caminho}  ->  {motivo}")
                achados += 1
    print(f"Total de arquivos sigilosos encontrados: {achados}")
    if imagens:
        print(f"Atenção: {imagens} imagem(ns). Foto de pessoa (antes e depois) não se descobre pelo "
              "nome: alguém precisa olhar.")
    return 0


def main():
    for saida in (sys.stdout, sys.stderr):
        saida.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) > 2 and sys.argv[1] == "--listar":
        return listar_sigilosos_da_pasta(sys.argv[2])
    try:
        dados = json.loads(sys.stdin.buffer.read().decode("utf-8"))
        comando = (dados.get("tool_input") or {}).get("command", "")
        if not COMANDOS_VIGIADOS.search(comando):
            return 0
        partida = dados.get("cwd") or "."
        destino = re.search(r"\bgit\s+-C\s+(\"[^\"]*\"|'[^']*'|\S+)", comando)
        if destino:
            partida = os.path.join(partida, os.path.expanduser(destino.group(1).strip("'\"")))
        raiz = git(partida, "rev-parse", "--show-toplevel")
        if not raiz:
            return 0
        pasta = raiz[0]
        liberados = liberados_pelo_dono(pasta)
        sigilosos = []
        for caminho in sorted(arquivos_que_entrariam_no_historico(pasta, comando)):
            motivo = motivo_do_sigilo(caminho, liberados)
            if motivo:
                sigilosos.append(f"  - {caminho} ({motivo})")
    except Exception:
        return 0
    if not sigilosos:
        return 0
    print(
        "BARRADO pelo gatilho bloquear-envio-de-segredos: estes arquivos sigilosos entrariam no "
        "histórico do Git:\n" + "\n".join(sigilosos[:20]) + "\n"
        "Corrija antes de continuar: mova cada um para _arquivos-confidenciais-fora-do-github/ (ou "
        "acrescente ao .gitignore). Se algum já foi commitado, tire do índice com "
        "`git rm --cached <arquivo>` e explique ao dono, porque o que já subiu continua no histórico. "
        f"Se for alarme falso, pergunte ao dono e só com o 'sim' dele acrescente o caminho em "
        f"{LISTA_DE_LIBERADOS}. Regras em .claude/rules/seguranca-github.md.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
