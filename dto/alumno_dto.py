"""
dto/alumno_dto.py
─────────────────
DTO principal para un documento alumno.
Encapsula la conversión entre dicts de MongoDB y objetos Python.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime    import datetime
from typing      import List, Optional

from bson        import ObjectId

from dto.contacto_dto       import ContactoDTO
from dto.historial_nota_dto import HistorialNotaDTO


@dataclass
class AlumnoDTO:
    nombre:          str                    = ""
    sexo:            str                    = ""
    fecha_ingreso:   Optional[datetime]     = None
    contacto:        ContactoDTO            = field(default_factory=ContactoDTO)
    historial_notas: List[HistorialNotaDTO] = field(default_factory=list)
    _id:             Optional[ObjectId]     = field(default=None, repr=False)

    # ── Conversión ────────────────────────────────────────────

    def to_dict(self) -> dict:
        doc: dict = {
            "nombre":          self.nombre,
            "sexo":            self.sexo,
            "fecha_ingreso":   self.fecha_ingreso or datetime.now(),
            "contacto":        self.contacto.to_dict(),
            "historial_notas": [h.to_dict() for h in self.historial_notas],
        }
        if self._id is not None:
            doc["_id"] = self._id
        return doc

    @classmethod
    def from_dict(cls, data: dict) -> "AlumnoDTO":
        return cls(
            _id            = data.get("_id"),
            nombre         = data.get("nombre", ""),
            sexo           = data.get("sexo", ""),
            fecha_ingreso  = data.get("fecha_ingreso"),
            contacto       = ContactoDTO.from_dict(data.get("contacto", {})),
            historial_notas = [
                HistorialNotaDTO.from_dict(h)
                for h in data.get("historial_notas", [])
            ],
        )

    # ── Representación ────────────────────────────────────────

    def __str__(self) -> str:
        fecha = (
            self.fecha_ingreso.strftime("%Y-%m-%d")
            if self.fecha_ingreso
            else "-"
        )
        notas = "\n".join(f"    • {h}" for h in self.historial_notas)
        return (
            f"\n  _id          : {self._id}\n"
            f"  Nombre       : {self.nombre}\n"
            f"  Sexo         : {self.sexo}\n"
            f"  Fecha ingreso: {fecha}\n"
            f"  Contacto     : {self.contacto}\n"
            f"  Historial    :\n{notas or '    (sin notas)'}\n"
            f"  {'─' * 50}"
        )
