"""
dao/main.py
───────────
Menú principal del sistema CRUD de Alumnos.
Importa funciones de consultas y operaciones y las expone
a través de un menú interactivo en la terminal.
"""

from config            import cliente
from dao.datos_iniciales import cargar_datos_iniciales
from dao.consultas      import (
    listar_alumnos,
    buscar_por_comparacion,
    buscar_por_regex,
    buscar_por_rango_fechas,
    buscar_en_subdocumento,
)
from dao.operaciones    import (
    crear_alumno,
    actualizar_campo_raiz,
    actualizar_subdocumento,
    eliminar_alumno,
)


# ── Menú ─────────────────────────────────────────────────────

_OPCIONES: dict[str, tuple[str, callable]] = {
    "1": ("Ver todos los alumnos",                        listar_alumnos),
    "2": ("Agregar nuevo alumno",                         crear_alumno),
    "3": ("Buscar por comparación (nota, sexo)",          buscar_por_comparacion),
    "4": ("Buscar por texto / patrón",                    buscar_por_regex),
    "5": ("Buscar por rango de fechas",                   buscar_por_rango_fechas),
    "6": ("Buscar dentro de subdocumento",                buscar_en_subdocumento),
    "7": ("Editar datos principales (nombre, sexo)",      actualizar_campo_raiz),
    "8": ("Editar subdocumento / historial de notas",     actualizar_subdocumento),
    "9": ("Eliminar alumno",                              eliminar_alumno),
}


def _mostrar_menu() -> None:
    print("\n" + "═" * 48)
    print("        SISTEMA CRUD — ALUMNOS MONGODB")
    print("═" * 48)
    grupos = [
        ("CONSULTAR",  ["1"]),
        ("CREAR",      ["2"]),
        ("BUSCAR",     ["3", "4", "5", "6"]),
        ("MODIFICAR",  ["7", "8"]),
        ("ELIMINAR",   ["9"]),
    ]
    for titulo, claves in grupos:
        print(f"\n  [ {titulo} ]")
        for k in claves:
            print(f"   {k}. {_OPCIONES[k][0]}")
    print("\n" + "─" * 48)
    print("   0. Salir")
    print("═" * 48)


def menu() -> None:
    """Punto de entrada del sistema CRUD."""
    cargar_datos_iniciales()

    while True:
        _mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "0":
            print("👋 Saliendo del sistema...")
            cliente.close()
            break
        elif opcion in _OPCIONES:
            _, funcion = _OPCIONES[opcion]
            funcion()
        else:
            print("⚠️  Opción inválida. Intente de nuevo.")


# ── Ejecución directa ────────────────────────────────────────
if __name__ == "__main__":
    menu()
