"""
dto/contacto_dto.py
───────────────────
DTO para el subdocumento «contacto» embebido en cada alumno.
"""

from dataclasses import dataclass, field


@dataclass
class ContactoDTO:
    email:     str = ""
    telefono:  str = ""
    direccion: str = ""

    # ── Conversión ────────────────────────────────────────────

    def to_dict(self) -> dict:
        return {
            "email":     self.email,
            "telefono":  self.telefono,
            "direccion": self.direccion,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "ContactoDTO":
        return cls(
            email     = data.get("email",     ""),
            telefono  = data.get("telefono",  ""),
            direccion = data.get("direccion", ""),
        )

    def __str__(self) -> str:
        return (
            f"email={self.email} | "
            f"tel={self.telefono} | "
            f"dir={self.direccion}"
        )
