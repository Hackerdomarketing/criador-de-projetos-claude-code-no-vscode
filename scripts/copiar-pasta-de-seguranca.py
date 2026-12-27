#!/usr/bin/env python3
"""Cópia de segurança de uma pasta inteira antes de mexer nela. Nunca apaga nem muda o original.

Uso: python3 copiar-pasta-de-seguranca.py <pasta>
Destino único: a pasta `backups-de-projetos` dentro de Documentos.
"""
import shutil
import subprocess
import sys
import time
from pathlib import Path


def pasta_documentos():
    """Documentos no Mac e no Windows; no Linux pode ter outro nome (ex.: Documentos)."""
    if sys.platform.startswith("linux") and shutil.which("xdg-user-dir"):
        caminho = subprocess.run(
            ["xdg-user-dir", "DOCUMENTS"], capture_output=True, text=True
        ).stdout.strip()
        if caminho and Path(caminho) != Path.home():
            return Path(caminho)
    return Path.home() / "Documents"


def main():
    if len(sys.argv) < 2 or not sys.argv[1].strip():
        sys.exit("Uso: copiar-pasta-de-seguranca.py <pasta>")
    origem = Path(sys.argv[1]).expanduser().resolve()
    if not origem.is_dir():
        sys.exit(f"ERRO: a pasta {origem} não existe.")
    base = pasta_documentos() / "backups-de-projetos"
    destino = (base / f"{origem.name}-backup-{time.strftime('%Y%m%d-%H%M%S')}").resolve()
    if origem == destino or origem in destino.parents:
        sys.exit("ERRO: o destino fica dentro da própria pasta. Escolha outro destino.")
    shutil.copytree(origem, destino, symlinks=True)
    print(f"Cópia de segurança criada em: {destino}")
    print("Avise o dono: a cópia leva junto os arquivos sigilosos; guarde-a só neste computador.")


if __name__ == "__main__":
    main()
