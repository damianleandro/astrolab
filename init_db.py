"""Inicializa la base de datos SQLite de AstroLab Open (perfiles y diario de auditoría)."""

from src.core.db import init_db


def main() -> None:
    db_path = init_db()
    print(f"Base de datos inicializada correctamente en: {db_path}")


if __name__ == "__main__":
    main()
