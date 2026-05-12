"""
dto/historial_nota_dto.py
─────────────────────────
DTO para cada elemento del array «historial_notas».
"""

from dataclasses import dataclass


@dataclass
class HistorialNotaDTO:
    asignatura: str   = ""
    nota:       float = 0.0
    semestre:   int   = 1

    # ── Conversión ────────────────────────────────────────────

    def to_dict(self) -> dict:
        return {
            "asignatura": self.asignatura,
            "nota":       self.nota,
            "semestre":   self.semestre,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "HistorialNotaDTO":
        return cls(
            asignatura = data.get("asignatura", ""),
            nota       = float(data.get("nota", 0.0)),
            semestre   = int(data.get("semestre", 1)),
        )

    def __str__(self) -> str:
        return (
            f"{self.asignatura} — "
            f"Nota: {self.nota} | "
            f"Semestre: {self.semestre}"
        )
