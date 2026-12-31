"""Punto de entrada ligero para ejecutar AstroLab en local o en Cloud Run ($PORT)."""

import os
import uvicorn


def main() -> None:
    port = int(os.environ.get("PORT", "8080"))
    uvicorn.run("src.app.main:app", host="0.0.0.0", port=port)


if __name__ == "__main__":
    main()
