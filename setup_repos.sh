#!/usr/bin/env bash
set -euo pipefail

mkdir -p data

echo "Instalando dependencias principales de Python..."
pip install -r requirements.txt

echo "Inicializando base de datos SQLite local..."
python3 init_db.py

if [[ "${1:-}" == "--with-external-repos" ]]; then
  mkdir -p repos data/raw_en data/processed_es
  echo "Clonando repositorios externos opcionales (modo idempotente)..."
  [[ -d repos/tarot-json ]] || git clone --depth 1 https://github.com/metabismuth/tarot-json.git repos/tarot-json
  [[ -d repos/immanuel-python ]] || git clone --depth 1 https://github.com/theriftlab/immanuel-python.git repos/immanuel-python
  echo "Repositorios opcionales listos en ./repos/"
fi

echo "Listo. Arranca la web con: uvicorn src.app.main:app --reload"
