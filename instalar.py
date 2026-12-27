#!/usr/bin/env python3
"""CRIADOR DE PROJETOS — instalação e atualização no Mac, no Windows e no Linux.

Uso:  python3 instalar.py        (no Windows: py -3 instalar.py  ou  python instalar.py)

1. Copia a skill para ~/.claude/skills/criador-de-projetos/ (espelha esta pasta).
2. Coloca as frases de ativação no ~/.claude/CLAUDE.md, se ainda não existirem.
3. Desliga o antigo gatilho da memória, se ele ainda estiver instalado (com cópia antes).
"""
import json
import platform
import re
import shutil
import sys
import time
from pathlib import Path

ORIGEM = Path(__file__).resolve().parent
CASA = Path.home()
DESTINO = CASA / ".claude" / "skills" / "criador-de-projetos"
SETTINGS = CASA / ".claude" / "settings.json"
CLAUDE_MD = CASA / ".claude" / "CLAUDE.md"
GATILHO_ANTIGO = "cobrar-memoria-do-projeto.py"

# Nunca copiados e nunca apagados no destino.
PASTAS_PRESERVADAS = {".git", ".vscode", "__pycache__"}
ARQUIVOS_PRESERVADOS_NA_RAIZ = {
    ".memoria-do-dia.md", ".memoria-ultimas-tarefas.md", ".memoria-projeto.md", "CLAUDE.md",
}

ARQUIVOS_OBRIGATORIOS = [
    "SKILL.md", "AGENTE.md", "FORMAS-E-REGRAS-DE-PASTAS.md", "ARQUITETURA-MENTAL.md",
    "REGRA-ATIVACAO.md", "templates/CLAUDE.md", "templates/AGENTS.md",
    "templates/projeto-marketing/CONTEXT.md",
    "templates/projeto-marketing/_arquivos-confidenciais-fora-do-github/README.md",
    "templates/pasta-claude-do-projeto/settings.json",
    "templates/pasta-claude-do-projeto/hooks/bloquear-envio-de-segredos.py",
    "templates/rules-projeto/seguranca-github.md",
    "scripts/preparar-gatilho-de-seguranca.py", "scripts/copiar-pasta-de-seguranca.py",
]

FRASES_DE_ATIVACAO = """

## CRIADOR DE PROJETOS

Quando o usuario usar qualquer uma destas frases, ative a skill `criador-de-projetos`:

**Triggers de criacao (geral):**
- "cria um projeto", "novo projeto", "criar um sistema", "desenvolve um"
- "quero criar", "faz um app", "preciso de um", "monta um"
- "cria as pastas de um projeto", "cria as pastas do projeto"

**Triggers de marketing:**
- "projeto de marketing", "projeto de copy", "projeto de VSL"
- "funil do cliente", "cria o funil", "monta o projeto do cliente"
- "novo cliente" (no contexto de copy/funil)

**Triggers de pasta que ja existe:**
- "organiza essa pasta", "ja tenho uma pasta", "adota esse projeto", "coloca o criador nessa pasta"

**Triggers de estrutura:**
- "onde coloco", "qual pasta", "como organizo", "estrutura de pastas"

**Acao:** Usar a skill `criador-de-projetos` que carrega o protocolo completo (criar ou adotar pasta).
"""


def relativos(base):
    for caminho in sorted(base.rglob("*")):
        relativo = caminho.relative_to(base)
        if PASTAS_PRESERVADAS & set(relativo.parts) or relativo.name == ".DS_Store":
            continue
        if relativo.parts[0] == ".claude" or relativo.as_posix() in ARQUIVOS_PRESERVADOS_NA_RAIZ:
            continue
        yield relativo


def copiar_skill():
    if DESTINO.exists() and DESTINO.resolve() == ORIGEM:
        print(f"  A skill já está em {DESTINO} (nada a copiar)")
        return
    if not (ORIGEM / "SKILL.md").is_file():
        sys.exit("ERRO: rode o instalador de dentro da pasta da skill.")
    DESTINO.mkdir(parents=True, exist_ok=True)
    novos = set(relativos(ORIGEM))
    # Espelho: sai do destino o que saiu da origem (mais fundo primeiro).
    for relativo in sorted(relativos(DESTINO), key=lambda r: len(r.parts), reverse=True):
        if relativo not in novos:
            alvo = DESTINO / relativo
            if alvo.is_dir() and not alvo.is_symlink():
                if not any(alvo.iterdir()):
                    alvo.rmdir()
            else:
                alvo.unlink()
    for relativo in sorted(novos):
        if (ORIGEM / relativo).is_dir():
            (DESTINO / relativo).mkdir(parents=True, exist_ok=True)
        else:
            (DESTINO / relativo).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ORIGEM / relativo, DESTINO / relativo)
    print(f"  Arquivos copiados para {DESTINO}")


def configurar_frases():
    CLAUDE_MD.parent.mkdir(parents=True, exist_ok=True)
    atual = CLAUDE_MD.read_text(encoding="utf-8") if CLAUDE_MD.exists() else ""
    # Aceita o título atual e o antigo ("V5"), para nunca criar uma segunda seção.
    if re.search(r"^## CRIADOR DE PROJETOS( V5)?[ \t\r]*$", atual, re.MULTILINE):
        print("  As frases de ativação já estavam configuradas")
        return
    with CLAUDE_MD.open("a", encoding="utf-8") as arquivo:
        arquivo.write(FRASES_DE_ATIVACAO)
    print("  Frases de ativação configuradas no CLAUDE.md")


def desligar_gatilho_antigo():
    if SETTINGS.exists():
        try:
            configuracao = json.loads(SETTINGS.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print("  ATENÇÃO: o settings.json está com defeito; nada foi mexido.")
            return
        novas, removeu = [], False
        for grupo in configuracao.get("hooks", {}).get("Stop", []):
            gatilhos = [g for g in grupo.get("hooks", []) if GATILHO_ANTIGO not in json.dumps(g)]
            removeu = removeu or len(gatilhos) != len(grupo.get("hooks", []))
            if gatilhos:
                novas.append({**grupo, "hooks": gatilhos})
        if removeu:
            copia = SETTINGS.with_name(f"settings.json.antes-do-criador-{time.strftime('%Y%m%d-%H%M%S')}")
            shutil.copy2(SETTINGS, copia)
            if novas:
                configuracao["hooks"]["Stop"] = novas
            else:
                del configuracao["hooks"]["Stop"]
            SETTINGS.write_text(
                json.dumps(configuracao, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
            )
            print(f"  Gatilho antigo desligado (cópia de segurança: {copia})")
        else:
            print("  O gatilho antigo já não estava ligado")
    else:
        print("  Nada a desligar")
    antigo = CASA / ".claude" / "hooks" / GATILHO_ANTIGO
    if antigo.is_file():
        guarda = CASA / ".claude" / "backups" / f"gatilho-da-memoria-desligado-{time.strftime('%Y%m%d-%H%M%S')}"
        guarda.mkdir(parents=True, exist_ok=True)
        shutil.move(str(antigo), str(guarda / GATILHO_ANTIGO))
        print(f"  Script antigo guardado em {guarda}")


def main():
    for saida in (sys.stdout, sys.stderr):
        saida.reconfigure(encoding="utf-8", errors="replace")
    atualizacao = (DESTINO / "SKILL.md").is_file()
    print(f"CRIADOR DE PROJETOS — {'atualização' if atualizacao else 'instalação nova'} ({platform.system()})")
    print("[1/3] Copiando arquivos...")
    copiar_skill()
    print("[2/3] Frases de ativação no CLAUDE.md global...")
    configurar_frases()
    print("[3/3] Antigo gatilho da memória...")
    desligar_gatilho_antigo()
    faltando = [a for a in ARQUIVOS_OBRIGATORIOS if not (DESTINO / a).is_file()]
    if faltando:
        sys.exit("Instalação com erros. Faltam: " + ", ".join(faltando))
    print("PRONTO. Abra o Claude Code e diga \"cria um projeto\" ou \"organiza essa pasta\".")


if __name__ == "__main__":
    main()
