"""
dao/operaciones.py
──────────────────
Funciones de escritura (CREATE / UPDATE / DELETE) sobre la colección alumnos.
"""

from datetime      import datetime
from bson          import ObjectId
from config        import coleccion
from dao.utilidades import imprimir_alumno
from dto            import AlumnoDTO, ContactoDTO, HistorialNotaDTO


# ── Helpers ──────────────────────────────────────────────────

def _pedir_oid(label: str = "ID del alumno") -> ObjectId | None:
    """Pide un ObjectId por consola y lo valida."""
    id_str = input(f"{label}: ").strip()
    try:
        return ObjectId(id_str)
    except Exception:
        print("ID inválido.")
        return None


def _buscar_alumno(oid: ObjectId) -> dict | None:
    alumno = coleccion.find_one({"_id": oid})
    if not alumno:
        print("Alumno no encontrado.")
    return alumno


# ── CREATE ───────────────────────────────────────────────────

def crear_alumno() -> None:
    """Inserta un nuevo documento alumno ingresado por el usuario."""
    print("\n─── CREAR ALUMNO ───")
    nombre    = input("Nombre completo          : ").strip()
    sexo      = input("Sexo (M/F)               : ").strip().upper()
    fecha_str = input("Fecha ingreso (YYYY-MM-DD): ").strip()
    email     = input("Email                    : ").strip()
    telefono  = input("Teléfono                 : ").strip()
    direccion = input("Dirección                : ").strip()

    historial: list[HistorialNotaDTO] = []
    print("Ingresa notas (deja la asignatura en blanco para terminar):")
    while True:
        asig = input("  Asignatura : ").strip()
        if not asig:
            break
        try:
            nota     = float(input("  Nota       : "))
            semestre = int(input("  Semestre   : "))
        except ValueError:
            print("  Valor inválido, nota/semestre ignorados.")
            continue
        historial.append(HistorialNotaDTO(asig, nota, semestre))

    try:
        fecha = datetime.strptime(fecha_str, "%Y-%m-%d")
    except ValueError:
        fecha = datetime.now()
        print("Fecha inválida — se usará la fecha actual.")

    alumno = AlumnoDTO(
        nombre          = nombre,
        sexo            = sexo,
        fecha_ingreso   = fecha,
        contacto        = ContactoDTO(email, telefono, direccion),
        historial_notas = historial,
    )

    resultado = coleccion.insert_one(alumno.to_dict())
    print(f"✅ Alumno creado con ID: {resultado.inserted_id}")


# ── UPDATE — campo raíz ──────────────────────────────────────

def actualizar_campo_raiz() -> None:
    """Actualiza nombre o sexo de un alumno (campos del documento raíz)."""
    print("\n─── ACTUALIZAR CAMPO RAÍZ ───")
    oid = _pedir_oid()
    if oid is None:
        return

    alumno = _buscar_alumno(oid)
    if alumno is None:
        return

    print("\nANTES:")
    imprimir_alumno(alumno)

    campos_validos = ("nombre", "sexo")
    campo = input(f"Campo a modificar {campos_validos}: ").strip()
    if campo not in campos_validos:
        print("Campo no permitido.")
        return

    valor = input("Nuevo valor: ").strip()
    coleccion.update_one({"_id": oid}, {"$set": {campo: valor}})

    print("\nDESPUÉS:")
    imprimir_alumno(coleccion.find_one({"_id": oid}))


# ── UPDATE — subdocumento / array ────────────────────────────

def actualizar_subdocumento() -> None:
    """
    Actualiza datos dentro de subdocumentos o arrays:
      1) Email en contacto
      2) Agregar nota al historial ($push)
      3) Actualizar nota de asignatura existente ($ posicional)
    """
    print("\n─── ACTUALIZAR SUBDOCUMENTO / ARRAY ───")
    print(" 1) Actualizar email en contacto")
    print(" 2) Agregar nota al historial  ($push)")
    print(" 3) Cambiar nota de una asignatura  ($ posicional)")
    op = input("Seleccione: ").strip()

    oid = _pedir_oid()
    if oid is None:
        return

    alumno = _buscar_alumno(oid)
    if alumno is None:
        return

    if op == "1":
        nuevo_email = input("Nuevo email: ").strip()
        coleccion.update_one({"_id": oid}, {"$set": {"contacto.email": nuevo_email}})
        print("✅ Email actualizado.")

    elif op == "2":
        asig     = input("Asignatura : ").strip()
        try:
            nota     = float(input("Nota       : "))
            semestre = int(input("Semestre   : "))
        except ValueError:
            print("Valores inválidos.")
            return
        nueva_nota = HistorialNotaDTO(asig, nota, semestre).to_dict()
        coleccion.update_one({"_id": oid}, {"$push": {"historial_notas": nueva_nota}})
        print("✅ Nota añadida al historial.")

    elif op == "3":
        asig = input("Asignatura a modificar: ").strip()
        try:
            nueva_nota = float(input("Nueva nota : "))
        except ValueError:
            print("Nota inválida.")
            return
        resultado = coleccion.update_one(
            {"_id": oid, "historial_notas.asignatura": asig},
            {"$set": {"historial_notas.$.nota": nueva_nota}},
        )
        if resultado.matched_count:
            print("✅ Nota actualizada.")
        else:
            print("Asignatura no encontrada en el historial.")
    else:
        print("Opción no válida.")


# ── DELETE ───────────────────────────────────────────────────

def eliminar_alumno() -> None:
    """Elimina un documento de alumno por su _id, con confirmación."""
    print("\n─── ELIMINAR ALUMNO ───")
    oid = _pedir_oid()
    if oid is None:
        return

    alumno = _buscar_alumno(oid)
    if alumno is None:
        return

    imprimir_alumno(alumno)
    confirm = input("¿Confirma la eliminación? (s/N): ").strip().lower()
    if confirm != "s":
        print("Operación cancelada.")
        return

    coleccion.delete_one({"_id": oid})
    print("✅ Alumno eliminado.")
