# Sistema CRUD — Alumnos MongoDB

Aplicación de consola en Python para gestionar alumnos usando MongoDB.

## Estructura del proyecto

```
proyecto/
├── main.py               ← punto de entrada
├── config.py             ← cliente MongoDB global
├── requirements.txt
├── __init__.py
│
├── env/
│   ├── __init__.py       ← carga y expone variables del .env
│   └── .env              ← configuración de conexión (editar aquí)
│
├── dto/
│   ├── __init__.py       ← expone AlumnoDTO, ContactoDTO, HistorialNotaDTO
│   ├── alumno_dto.py
│   ├── contacto_dto.py
│   └── historial_nota_dto.py
│
└── dao/
    ├── __init__.py       ← expone menu()
    ├── main.py           ← menú interactivo
    ├── datos_iniciales.py
    ├── consultas.py      ← READ (listar, comparar, regex, fechas, subdoc)
    ├── operaciones.py    ← CREATE / UPDATE / DELETE
    └── utilidades.py
```

## Configuración rápida

1. Edita `env/.env` con tus datos de conexión:

```env
# Conexión local (por defecto)
MONGO_HOST=localhost
MONGO_PUERTO=27017
MONGO_BASEDATOS=escuela
MONGO_COLECCION=alumnos

# O pega tu cadena de Atlas:
# MONGO_URI=mongodb+srv://usuario:clave@cluster.mongodb.net/
```

2. Instala dependencias:

```bash
pip install -r requirements.txt
```

3. Ejecuta:

```bash
python main.py
```

## Variables disponibles en `env/`

| Variable            | Descripción                        | Default          |
|---------------------|------------------------------------|------------------|
| `MONGO_HOST`        | Hostname del servidor              | `localhost`      |
| `MONGO_PUERTO`      | Puerto                             | `27017`          |
| `MONGO_BASEDATOS`   | Nombre de la base de datos         | `escuela`        |
| `MONGO_COLECCION`   | Nombre de la colección             | `alumnos`        |
| `MONGO_TIEMPO_FUERA`| Timeout de conexión en ms          | `5000`           |
| `MONGO_URI`         | URI completa (anula HOST y PUERTO) | _(auto-generada)_|
