"""
dao/utilidades.py
─────────────────
Funciones de apoyo compartidas dentro del paquete dao.
"""

from dto import AlumnoDTO


def imprimir_alumno(doc: dict) -> None:
    """Imprime un documento de alumno en formato legible."""
    alumno = AlumnoDTO.from_dict(doc)
    print(alumno)
