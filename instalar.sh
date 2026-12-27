#!/bin/bash
# Atalho para Mac e Linux. O instalador de verdade é o instalar.py, que também roda no Windows
# (py -3 instalar.py  ou  python instalar.py).
exec python3 "$(cd "$(dirname "$0")" && pwd)/instalar.py" "$@"
