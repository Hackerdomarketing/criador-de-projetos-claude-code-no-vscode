#!/usr/bin/env python3
"""Instala a trava de arquivos sigilosos num projeto, no Mac, no Windows ou no Linux.

Uso (no Windows, troque `python3` por `py -3` ou `python`):
    python3 preparar-gatilho-de-seguranca.py <pasta-do-projeto>

Faz: copia o gatilho para `.claude/hooks/` e acrescenta o registro em `.claude/settings.json`
com o comando de Python que existe neste computador. O que já existia no settings.json fica.
Rodar de novo é seguro (serve também quando o projeto muda de computador).
"""
import json
import platform
import shutil
import subprocess
import sys
from pathlib import Path

MODELOS = Path(__file__).resolve().parent.parent / "templates" / "pasta-claude-do-projeto"
NOME_DO_GATILHO = "bloquear-envio-de-segredos.py"


def comando_do_python():
    """Devolve (comando, argumentos) do Python 3 que responde neste sistema."""
    if platform.system() == "Windows":
        candidatos = [("py", ["-3"]), ("python", []), ("python3", [])]
    else:
        candidatos = [("python3", []), ("python", [])]
    for comando, argumentos in candidatos:
        if not shutil.which(comando):
            continue
        try:
            teste = subprocess.run(
                [comando, *argumentos, "-c", "import sys; print(sys.version_info[0])"],
                capture_output=True, text=True, timeout=20,
            )
        except (OSError, subprocess.TimeoutExpired):
            continue
        if teste.returncode == 0 and teste.stdout.strip() == "3":
            return comando, argumentos
    sys.exit("ERRO: não achei o Python 3 neste computador. Instale em python.org e rode de novo.")


def main():
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        sys.exit("Uso: preparar-gatilho-de-seguranca.py <pasta-do-projeto>")
    projeto = Path(sys.argv[1]).expanduser()
    if not projeto.is_dir():
        sys.exit(f"ERRO: a pasta {projeto} não existe.")
    comando, argumentos = comando_do_python()

    modelo = json.loads((MODELOS / "settings.json").read_text(encoding="utf-8"))
    grupo = modelo["hooks"]["PreToolUse"][0]
    gatilho = grupo["hooks"][0]
    gatilho["command"] = comando
    gatilho["args"] = argumentos + gatilho["args"]

    caminho = projeto / ".claude" / "settings.json"
    configuracao = {}
    if caminho.exists():
        try:
            configuracao = json.loads(caminho.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            sys.exit(f"ERRO: {caminho} está com defeito; nada foi mexido. Corrija e rode de novo.")
        shutil.copy2(caminho, caminho.with_name("settings.json.antes-do-criador"))

    grupos = []
    for existente in configuracao.setdefault("hooks", {}).get("PreToolUse", []):
        outros = [g for g in existente.get("hooks", []) if NOME_DO_GATILHO not in json.dumps(g)]
        if outros:
            grupos.append({**existente, "hooks": outros})
    configuracao["hooks"]["PreToolUse"] = grupos + [grupo]

    (projeto / ".claude" / "hooks").mkdir(parents=True, exist_ok=True)
    shutil.copy2(MODELOS / "hooks" / NOME_DO_GATILHO, projeto / ".claude" / "hooks" / NOME_DO_GATILHO)
    caminho.write_text(json.dumps(configuracao, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Sistema: {platform.system()} | comando do Python: {' '.join([comando, *argumentos])}")
    print(f"Trava instalada em {projeto / '.claude'}")


if __name__ == "__main__":
    main()
