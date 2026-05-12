"""
dao/consultas.py
────────────────
Funciones de lectura (READ) sobre la colección alumnos.
Cubre: listar, comparación, regex, rango de fechas, subdocumento.
"""

from datetime      import datetime
from config        import coleccion
from dao.utilidades import imprimir_alumno


# ── 1. Listar todos ──────────────────────────────────────────

def listar_alumnos() -> None:
    """Muestra todos los documentos de la colección."""
    print("\n─── LISTA DE ALUMNOS ───")
    total = 0
    for doc in coleccion.find():
        imprimir_alumno(doc)
        total += 1
    print(f"Total: {total} alumno(s).")


# ── 2. Operadores de comparación ─────────────────────────────

def buscar_por_comparacion() -> None:
    """Busca usando operadores $gt / $lt / $gte / $lte / $ne  o  $in."""
    print("\n─── BUSCAR POR COMPARACIÓN ───")
    print(" 1) Por nota en historial  ($gt, $lt, $gte, $lte, $ne)")
    print(" 2) Por sexo              ($in)")
    op = input("Seleccione: ").strip()

    if op == "1":
        operador = input("Operador ($gt / $lt / $gte / $lte / $ne): ").strip()
        if operador not in ("$gt", "$lt", "$gte", "$lte", "$ne"):
            print("Operador no válido.")
            return
        valor = float(input("Valor de nota: "))
        docs  = coleccion.find(
            {"historial_notas": {"$elemMatch": {"nota": {operador: valor}}}},
            {"nombre": 1, "historial_notas": 1},
        )
        encontrados = list(docs)
        if encontrados:
            for d in encontrados:
                print(f"  {d['nombre']} → {d['historial_notas']}")
        else:
            print("Sin resultados.")

    elif op == "2":
        entrada = input("Sexos a buscar separados por coma (ej: M,F): ").strip()
        sexos   = [s.strip().upper() for s in entrada.split(",") if s.strip()]
        docs    = coleccion.find({"sexo": {"$in": sexos}}, {"nombre": 1, "sexo": 1})
        for d in docs:
            print(f"  {d['nombre']} — {d['sexo']}")
    else:
        print("Opción no válida.")


# ── 3. Expresión regular ─────────────────────────────────────

def buscar_por_regex() -> None:
    """Busca alumnos cuyo nombre coincida con un patrón."""
    print("\n─── BUSCAR POR EXPRESIÓN REGULAR ───")
    patron = input("Parte del nombre a buscar: ").strip()
    if not patron:
        print("Patrón vacío, cancelado.")
        return
    docs = coleccion.find(
        {"nombre": {"$regex": patron, "$options": "i"}},
        {"nombre": 1, "sexo": 1, "contacto.email": 1},
    )
    encontrados = list(docs)
    if encontrados:
        for d in encontrados:
            print(
                f"  {d['_id']} | {d['nombre']} | "
                f"{d.get('sexo')} | {d.get('contacto', {}).get('email')}"
            )
    else:
        print("Sin resultados.")


# ── 4. Rango de fechas ───────────────────────────────────────

def buscar_por_rango_fechas() -> None:
    """Busca alumnos cuya fecha_ingreso esté en un intervalo."""
    print("\n─── BUSCAR POR RANGO DE FECHAS ───")
    desde_str = input("Desde (YYYY-MM-DD): ").strip()
    hasta_str = input("Hasta (YYYY-MM-DD): ").strip()

    try:
        desde = datetime.strptime(desde_str, "%Y-%m-%d")
        hasta = datetime.strptime(hasta_str, "%Y-%m-%d")
    except ValueError:
        print("Formato de fecha inválido. Use YYYY-MM-DD.")
        return

    docs = coleccion.find(
        {"fecha_ingreso": {"$gte": desde, "$lte": hasta}},
        {"nombre": 1, "fecha_ingreso": 1},
    )
    encontrados = list(docs)
    if encontrados:
        for d in encontrados:
            fi = d["fecha_ingreso"]
            print(f"  {d['nombre']} — Ingreso: {fi.strftime('%Y-%m-%d') if fi else '-'}")
    else:
        print("Sin resultados en ese rango.")


# ── 5. Búsqueda dentro de subdocumento ───────────────────────

def buscar_en_subdocumento() -> None:
    """Busca en campos anidados: email del contacto o asignatura en historial."""
    print("\n─── BUSCAR DENTRO DE SUBDOCUMENTO ───")
    print(" 1) Por email de contacto")
    print(" 2) Por asignatura en historial_notas")
    op = input("Seleccione: ").strip()

    if op == "1":
        email = input("Email a buscar: ").strip()
        docs  = coleccion.find(
            {"contacto.email": {"$regex": email, "$options": "i"}},
            {"nombre": 1, "contacto.email": 1},
        )
        for d in docs:
            print(f"  {d['nombre']} — {d.get('contacto', {}).get('email')}")

    elif op == "2":
        asig  = input("Asignatura a buscar: ").strip()
        docs  = coleccion.find(
            {"historial_notas.asignatura": {"$regex": asig, "$options": "i"}},
            {"nombre": 1, "historial_notas": 1},
        )
        for d in docs:
            notas_filtradas = [
                h for h in d.get("historial_notas", [])
                if asig.lower() in h.get("asignatura", "").lower()
            ]
            print(f"  {d['nombre']} → {notas_filtradas}")
    else:
        print("Opción no válida.")
