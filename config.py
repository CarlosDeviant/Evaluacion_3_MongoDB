"""
config.py
─────────
Gestión centralizada de la conexión a MongoDB.
Lee la configuración desde el paquete `env` (que a su vez
lee el archivo env/.env).

Exporta:
    cliente   – instancia MongoClient activa
    baseDatos – objeto Database
    coleccion – objeto Collection (alumnos)
"""

import pymongo
from pymongo.errors import ServerSelectionTimeoutError, OperationFailure

from env import (
    MONGO_URI,
    MONGO_BASEDATOS,
    MONGO_COLECCION,
    MONGO_TIEMPO_FUERA,
)

# ── Crear cliente global ─────────────────────────────────────
try:
    cliente = pymongo.MongoClient(MONGO_URI, serverSelectionTimeoutMS=MONGO_TIEMPO_FUERA)
    # Verificar conexión de inmediato (lanza excepción si falla)
    cliente.server_info()
except ServerSelectionTimeoutError:
    raise ConnectionError(
        f" No se pudo conectar a MongoDB en {MONGO_URI}\n"
        "   Verifica que el servidor esté activo o revisa env/.env"
    )
except OperationFailure as e:
    raise ConnectionError(f" Credenciales incorrectas: {e}")

baseDatos = cliente[MONGO_BASEDATOS]
coleccion = baseDatos[MONGO_COLECCION]


def conectar_mongo() -> None:
    """Imprime información de la conexión activa (diagnóstico)."""
    info = cliente.server_info()
    print(" Conexión a MongoDB exitosa")
    print(f"   Versión del servidor : {info['version']}")
    print(f"   URI                  : {MONGO_URI}")
    print(f"   Base de datos        : {MONGO_BASEDATOS}")
    print(f"   Colección            : {MONGO_COLECCION}")


print("Inicializando conexión a MongoDB...")
conectar_mongo()