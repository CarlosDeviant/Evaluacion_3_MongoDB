"""
dao/datos_iniciales.py
──────────────────────
Carga 8 documentos de ejemplo si la colección está vacía.
"""

from datetime import datetime
from config   import coleccion
from dto      import AlumnoDTO, ContactoDTO, HistorialNotaDTO


def cargar_datos_iniciales() -> None:
    """Inserta los alumnos de ejemplo solo si la colección está vacía."""
    if coleccion.count_documents({}) > 0:
        return

    _alumnos_ejemplo = [
        AlumnoDTO(
            nombre="Ana García", sexo="F",
            fecha_ingreso=datetime(2023, 3, 1),
            contacto=ContactoDTO("ana@mail.com", "912345678", "Av. Principal 10"),
            historial_notas=[
                HistorialNotaDTO("Matemáticas",  6.5, 1),
                HistorialNotaDTO("Programación", 7.0, 1),
            ],
        ),
        AlumnoDTO(
            nombre="Carlos Pérez", sexo="M",
            fecha_ingreso=datetime(2023, 3, 1),
            contacto=ContactoDTO("carlos@mail.com", "923456789", "Calle 2 #45"),
            historial_notas=[
                HistorialNotaDTO("Matemáticas", 5.0, 1),
                HistorialNotaDTO("Redes",       5.5, 1),
            ],
        ),
        AlumnoDTO(
            nombre="Sofía Rojas", sexo="F",
            fecha_ingreso=datetime(2023, 8, 1),
            contacto=ContactoDTO("sofia@mail.com", "934567890", "Pasaje 3 #12"),
            historial_notas=[
                HistorialNotaDTO("Base de Datos", 6.8, 2),
                HistorialNotaDTO("Redes",         6.0, 2),
            ],
        ),
        AlumnoDTO(
            nombre="Luis Morales", sexo="M",
            fecha_ingreso=datetime(2024, 3, 1),
            contacto=ContactoDTO("luis@mail.com", "945678901", "Av. Sur 88"),
            historial_notas=[
                HistorialNotaDTO("Programación", 4.5, 1),
                HistorialNotaDTO("Matemáticas",  3.9, 1),
            ],
        ),
        AlumnoDTO(
            nombre="Valentina Torres", sexo="F",
            fecha_ingreso=datetime(2024, 3, 1),
            contacto=ContactoDTO("valen@mail.com", "956789012", "Calle Norte 5"),
            historial_notas=[
                HistorialNotaDTO("Base de Datos", 7.0, 1),
                HistorialNotaDTO("Programación",  6.7, 1),
            ],
        ),
        AlumnoDTO(
            nombre="Diego Núñez", sexo="M",
            fecha_ingreso=datetime(2024, 8, 1),
            contacto=ContactoDTO("diego@mail.com", "967890123", "Pasaje Olivo 3"),
            historial_notas=[
                HistorialNotaDTO("Redes",       5.2, 2),
                HistorialNotaDTO("Matemáticas", 4.8, 2),
            ],
        ),
        AlumnoDTO(
            nombre="Camila Soto", sexo="F",
            fecha_ingreso=datetime(2025, 3, 1),
            contacto=ContactoDTO("camila@mail.com", "978901234", "Calle Primavera 9"),
            historial_notas=[
                HistorialNotaDTO("Programación", 6.2, 1),
                HistorialNotaDTO("Base de Datos", 5.9, 1),
            ],
        ),
        AlumnoDTO(
            nombre="Matías Fuentes", sexo="M",
            fecha_ingreso=datetime(2025, 3, 1),
            contacto=ContactoDTO("matias@mail.com", "989012345", "Av. Central 77"),
            historial_notas=[
                HistorialNotaDTO("Matemáticas",  6.0, 1),
                HistorialNotaDTO("Redes",        5.7, 1),
            ],
        ),
    ]

    documentos = [a.to_dict() for a in _alumnos_ejemplo]
    resultado  = coleccion.insert_many(documentos)
    print(f" {len(resultado.inserted_ids)} alumnos de ejemplo cargados.")
