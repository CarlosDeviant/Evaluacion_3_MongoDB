"""
env/__init__.py
───────────────
Carga las variables del archivo .env ubicado en esta misma
carpeta y las expone como constantes listas para importar.

Uso:
    from env import MONGO_URI, MONGO_BASEDATOS, MONGO_COLECCION, MONGO_TIEMPO_FUERA
"""

import os
from pathlib import Path

# ── Localizar y leer el archivo .env ────────────────────────
_ENV_PATH = Path(__file__).parent / ".env"


def _cargar_env(ruta: Path) -> dict:
    """Lee un archivo .env y retorna un dict {clave: valor}."""
    variables: dict = {}
    if not ruta.is_file():
        return variables
    with ruta.open(encoding="utf-8") as f:
        for linea in f:
            linea = linea.strip()
            if not linea or linea.startswith("#"):
                continue
            if "=" in linea:
                clave, _, valor = linea.partition("=")
                variables[clave.strip()] = valor.strip()
    return variables


_env = _cargar_env(_ENV_PATH)

# ── Valores con fallback a variables de sistema ──────────────
MONGO_HOST         = _env.get("MONGO_HOST",         os.getenv("MONGO_HOST",         "localhost"))
MONGO_PUERTO       = _env.get("MONGO_PUERTO",        os.getenv("MONGO_PUERTO",        "27017"))
MONGO_BASEDATOS    = _env.get("MONGO_BASEDATOS",     os.getenv("MONGO_BASEDATOS",     "escuela"))
MONGO_COLECCION    = _env.get("MONGO_COLECCION",     os.getenv("MONGO_COLECCION",     "alumnos"))
MONGO_TIEMPO_FUERA = int(_env.get("MONGO_TIEMPO_FUERA", os.getenv("MONGO_TIEMPO_FUERA", "5000")))

# URI: se respeta si viene definida directamente, si no se construye
_uri_definida = _env.get("MONGO_URI", os.getenv("MONGO_URI", ""))
MONGO_URI = _uri_definida if _uri_definida else f"mongodb://{MONGO_HOST}:{MONGO_PUERTO}/"
