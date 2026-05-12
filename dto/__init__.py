"""
dto/__init__.py
───────────────
Paquete DTO (Data Transfer Objects).
Expone las clases principales para facilitar importaciones.

Uso:
    from dto import AlumnoDTO, ContactoDTO, HistorialNotaDTO
"""

from dto.alumno_dto        import AlumnoDTO
from dto.contacto_dto      import ContactoDTO
from dto.historial_nota_dto import HistorialNotaDTO

__all__ = ["AlumnoDTO", "ContactoDTO", "HistorialNotaDTO"]
