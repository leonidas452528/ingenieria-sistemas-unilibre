# CRUD Estudiantes — Corte 2

Aplicación web full-stack para gestionar estudiantes. Backend con **FastAPI + MongoDB**, frontend con **HTML, CSS puro y JavaScript vanilla** sin frameworks.

Universidad Libre Cali · Programación Web · Quinto semestre

---

## Tabla de contenidos

- [Tecnologías](#tecnologías)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Base de datos](#base-de-datos)
- [API REST](#api-rest)
- [Frontend](#frontend)
- [Instalación y ejecución](#instalación-y-ejecución)
- [Requisitos previos](#requisitos-previos)

---

## Tecnologías

| Capa | Tecnología |
|---|---|
| Backend | Python 3.14 · FastAPI 0.111 · Uvicorn 0.29 |
| Base de datos | MongoDB 7 · PyMongo 4.7 |
| Validación | Pydantic 2.13 |
| Seguridad HTML | Bleach 6.1 |
| Editor de texto | TinyMCE 7 (CDN) |
| Frontend | HTML5 · CSS puro · JavaScript ES Modules |

---

## Estructura del proyecto

```
corte2_proyecto/
│
├── backend/
│   ├── main.py                   # Punto de entrada: FastAPI, CORS, monta frontend y static
│   ├── requirements.txt          # Dependencias Python
│   │
│   ├── seed.py                   # Pobla MongoDB con datos de prueba (ejecutar una vez)
│   │
│   ├── database/
│   │   └── connection.py         # Conexión singleton a MongoDB (MongoClient)
│   │
│   ├── schemas/
│   │   ├── estudiante_schema.py  # Modelos Pydantic: crear, actualizar, respuesta, paginación
│   │   └── geo_schema.py         # Modelos Pydantic: país, ciudad
│   │
│   ├── repositories/
│   │   ├── estudiante_repo.py    # Consultas MongoDB para estudiantes
│   │   └── geo_repo.py           # Consultas MongoDB para países y ciudades
│   │
│   ├── services/
│   │   ├── estudiante_service.py # Lógica de negocio: validaciones, paginación, foto
│   │   └── geo_service.py        # Lógica de negocio: países y ciudades en cascada
│   │
│   ├── routers/
│   │   ├── estudiantes.py        # Endpoints /api/estudiantes (CRUD + foto)
│   │   └── geo.py                # Endpoints /api/geo/paises y /api/geo/ciudades/{id}
│   │
│   ├── utils/
│   │   └── upload.py             # Guardar foto en disco, validar tipo y tamaño (max 5 MB)
│   │
│   └── static/
│       └── uploads/              # Fotos subidas (generado automáticamente)
│
└── frontend/
    ├── index.html                # Lista paginada de estudiantes con búsqueda y ordenamiento
    ├── agregar.html              # Formulario para crear un estudiante
    ├── editar.html               # Formulario para editar un estudiante existente
    ├── detalle.html              # Vista de detalle de un estudiante
    │
    ├── css/
    │   └── styles.css            # CSS puro completo (sin frameworks)
    │
    └── js/
        ├── api.js                # Capa HTTP: todas las llamadas al backend (fetch)
        ├── ui.js                 # Helpers de UI: toasts, spinner, renderizado
        ├── paginacion.js         # Lógica de paginación y controles de tabla
        └── select.js             # Select con búsqueda personalizado (reemplaza Select2)
```

---

## Base de datos

MongoDB con la base de datos `corte2_db` y tres colecciones:

```
paises                ciudades                  estudiantes
──────                ────────                  ───────────
_id: ObjectId         _id: ObjectId             _id: ObjectId
nombre: string        nombre: string            nombre: string
                      pais_id: ObjectId (ref)   email: string (único)
                                                descripcion: string (HTML)
                                                foto: string | null
                                                pais_id: ObjectId (ref)
                                                ciudad_id: ObjectId (ref)
                                                creado_en: Date
```

Los IDs son **ObjectId** de MongoDB, que la API serializa como string hexadecimal de 24 caracteres.

Datos de prueba: 5 países, 15 ciudades y 5 estudiantes (ver `backend/seed.py`).

---

## API REST

Base URL: `http://localhost:8000/api`

### Estudiantes

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/estudiantes` | Lista paginada con filtro y orden |
| `GET` | `/estudiantes/{id}` | Detalle de un estudiante |
| `POST` | `/estudiantes` | Crear estudiante (JSON) |
| `PUT` | `/estudiantes/{id}` | Actualizar estudiante (JSON) |
| `DELETE` | `/estudiantes/{id}` | Eliminar estudiante |
| `POST` | `/estudiantes/{id}/foto` | Subir o reemplazar foto (multipart) |

**Parámetros de `/estudiantes` (GET):**

| Parámetro | Tipo | Default | Descripción |
|---|---|---|---|
| `pagina` | int | 1 | Número de página |
| `por_pagina` | int | 10 | Resultados por página (máx. 100) |
| `busqueda` | string | — | Filtro por nombre o email |
| `orden` | string | `id` | Campo por el que ordenar |
| `direccion` | string | `ASC` | `ASC` o `DESC` |

### Geografía

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/geo/paises` | Lista todos los países |
| `GET` | `/geo/ciudades/{pais_id}` | Ciudades de un país (select en cascada) |

### Health check

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/health` | Estado de la API |

**Documentación interactiva:** `http://localhost:8000/docs` (Swagger UI generado por FastAPI)

---

## Frontend

| Página | Ruta | Función |
|---|---|---|
| Lista | `index.html` | Tabla con búsqueda, orden por columna y paginación |
| Agregar | `agregar.html` | Formulario con editor de texto enriquecido y carga de foto |
| Editar | `editar.html` | Igual que agregar, precargando los datos del estudiante |
| Detalle | `detalle.html` | Vista de solo lectura con foto, datos y descripción HTML |

El frontend se sirve directamente desde FastAPI: cualquier ruta no reconocida por la API devuelve el archivo correspondiente de `frontend/`.

---

## Instalación y ejecución

### 1. Base de datos

1. Instalar **MongoDB Community** desde [mongodb.com/try/download/community](https://www.mongodb.com/try/download/community)
2. Iniciar el servicio MongoDB (queda escuchando en `localhost:27017`)
3. Poblar con datos de prueba:

```bash
cd corte2_proyecto/backend
python seed.py
```

### 2. Backend

```bash
# Entrar a la carpeta del backend
cd corte2_proyecto/backend

# Instalar dependencias
pip install -r requirements.txt

# Iniciar el servidor
python -m uvicorn main:app --reload
```

El servidor queda disponible en `http://127.0.0.1:8000`.

### 3. Acceder al frontend

Abrir el navegador en:

```
http://127.0.0.1:8000/
```

No se necesita servidor separado para el frontend — FastAPI lo sirve como archivos estáticos.

---

## Requisitos previos

- Python 3.12 o superior
- MongoDB Community 7 corriendo en `localhost:27017`
- Navegador moderno con soporte para ES Modules (`type="module"`)

---

## Notas de configuración

La conexión a MongoDB se configura en `backend/database/connection.py`:

```python
MONGO_URI = "mongodb://localhost:27017"
MONGO_DB  = "corte2_db"
```

Las fotos subidas se almacenan en `backend/static/uploads/` y se sirven en la ruta `/static/uploads/<archivo>`.
