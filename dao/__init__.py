"""
dao/__init__.py
───────────────
Paquete DAO (Data Access Objects) para MongoDB.
Expone las funciones agrupadas por responsabilidad.

Uso rápido:
    from dao import menu                              # ejecutar CRUD completo
    from dao.consultas  import listar_alumnos         # solo consultas
    from dao.operaciones import crear_alumno          # solo escritura
"""

from dao.main import menu

__all__ = ["menu"]
