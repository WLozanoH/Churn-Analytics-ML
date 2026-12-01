"""Configuración centralizada para localizar los datos del proyecto."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

DEFAULT_DATA_PATH = Path("data/raw/data.json")


def resolve_data_path(project_root: str | Path | None = None) -> Path:
    """Resuelve la ruta del JSON respecto a la raíz del proyecto.

    ``TELECOMX_DATA_PATH`` puede configurarse en el entorno o en el archivo
    ``.env``. Si no se define, se utiliza ``data/raw/data.json``.
    """
    root = (
        Path(project_root).expanduser().resolve()
        if project_root is not None
        else Path(__file__).resolve().parents[2]
    )

    # El .env solo aporta valores por defecto; conserva variables ya exportadas.
    load_dotenv(root / ".env")
    configured_path = Path(
        os.getenv("TELECOMX_DATA_PATH", str(DEFAULT_DATA_PATH))
    ).expanduser()

    # Las rutas relativas siempre se interpretan desde la raíz del repositorio.
    if configured_path.is_absolute():
        return configured_path
    return (root / configured_path).resolve()
