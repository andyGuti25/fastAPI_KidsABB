# Árbol Binario de Búsqueda (ABB) - API REST con FastAPI

## Descripción

Implementación de un Árbol Binario de Búsqueda (BST) para gestionar información de niños mediante una API REST construida con FastAPI. El proyecto sigue la arquitectura de capas del scaffolding FastAPI.

## Arquitectura

```
order_api/
├── src/order_api/
│   ├── model/
│   │   └── abb_nino.py          # Modelo: NodoNino y ArbolBinarioNinos
│   ├── schemas/
│   │   └── nino_schema.py       # Schemas Pydantic para validación
│   ├── service/
│   │   └── nino_service.py      # Servicio: Lógica de negocio
│   ├── api/v1/endpoints/
│   │   └── ninos.py             # Endpoints REST
│   └── main.py                  # Aplicación FastAPI
└── tests/
    ├── test_abb_model.py        # Tests del modelo
    └── test_ninos_api.py        # Tests de la API
```

## Endpoints de la API

### Base URL: `/api/v1/ninos`

#### 1. **Crear Niño** (CREATE)
```http
POST /api/v1/ninos/
Content-Type: application/json

{
  "identificacion": 110,
  "nombre": "Roberto",
  "genero": "M"
}
```

**Respuesta exitosa (201):**
```json
{
  "success": true,
  "message": "Nino creado exitosamente"
}
```

#### 2. **Obtener Niño** (READ)
```http
GET /api/v1/ninos/{identificacion}
```

**Respuesta exitosa (200):**
```json
{
  "identificacion": 105,
  "nombre": "Maria",
  "genero": "F"
}
```

#### 3. **Actualizar Niño** (UPDATE)
```http
PUT /api/v1/ninos/{identificacion}
Content-Type: application/json

{
  "nombre": "Maria Jose",
  "genero": "F"
}
```

**Respuesta exitosa (200):**
```json
{
  "success": true,
  "message": "Nino actualizado exitosamente"
}
```

#### 4. **Eliminar Niño** (DELETE)
```http
DELETE /api/v1/ninos/{identificacion}
```

**Respuesta exitosa (200):**
```json
{
  "success": true,
  "message": "Nino eliminado exitosamente"
}
```

#### 5. **Listar Niños** (LIST)
```http
GET /api/v1/ninos/?recorrido=inorden
```

**Parámetros de consulta:**
- `recorrido`: `inorden` | `preorden` | `postorden` (default: `inorden`)

**Respuesta exitosa (200):**
```json
{
  "total": 7,
  "recorrido": "inorden",
  "ninos": [
    {"identificacion": 101, "nombre": "Pedro", "genero": "M"},
    {"identificacion": 103, "nombre": "Carlos", "genero": "M"},
    {"identificacion": 104, "nombre": "Lucia", "genero": "F"},
    {"identificacion": 105, "nombre": "Maria", "genero": "F"},
    {"identificacion": 106, "nombre": "Juan", "genero": "M"},
    {"identificacion": 107, "nombre": "Ana", "genero": "F"},
    {"identificacion": 108, "nombre": "Sofia", "genero": "F"}
  ]
}
```

#### 6. **Reiniciar Árbol**
```http
POST /api/v1/ninos/reiniciar
```

**Respuesta exitosa (200):**
```json
{
  "success": true,
  "message": "Arbol reiniciado con datos de ejemplo"
}
```

## Ejecutar la Aplicación

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2. Ejecutar el servidor
```bash
cd "c:\Users\Andres Felipe\Programación 3\order_api"
uvicorn order_api.main:app --reload --app-dir src
```

### 3. Acceder a la documentación
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Datos de Ejemplo

El árbol se inicializa automáticamente con 7 niños:

| ID  | Nombre | Género |
|-----|--------|--------|
| 101 | Pedro  | M      |
| 103 | Carlos | M      |
| 104 | Lucia  | F      |
| 105 | Maria  | F      |
| 106 | Juan   | M      |
| 107 | Ana    | F      |
| 108 | Sofia  | F      |

### Estructura del Árbol

```
         105 (Maria, F)
        /              \
    103 (Carlos, M)    107 (Ana, F)
    /      \           /         \
101 (Pedro) 104 (Lucia) 106 (Juan) 108 (Sofia)
```

## Recorridos del Árbol

### In-Orden (Ordenado por ID)
```
101 → 103 → 104 → 105 → 106 → 107 → 108
```

### Pre-Orden (Raíz primero)
```
105 → 103 → 101 → 104 → 107 → 106 → 108
```

### Post-Orden (Raíz último)
```
101 → 104 → 103 → 106 → 108 → 107 → 105
```

## Ejemplos de Uso con cURL

### Crear un niño
```bash
curl -X POST "http://localhost:8000/api/v1/ninos/" \
  -H "Content-Type: application/json" \
  -d '{"identificacion": 110, "nombre": "Roberto", "genero": "M"}'
```

### Obtener un niño
```bash
curl "http://localhost:8000/api/v1/ninos/105"
```

### Listar niños (in-orden)
```bash
curl "http://localhost:8000/api/v1/ninos/?recorrido=inorden"
```

### Actualizar un niño
```bash
curl -X PUT "http://localhost:8000/api/v1/ninos/105" \
  -H "Content-Type: application/json" \
  -d '{"nombre": "Maria Jose"}'
```

### Eliminar un niño
```bash
curl -X DELETE "http://localhost:8000/api/v1/ninos/101"
```

## Ejecutar Tests

### Todos los tests
```bash
python -m pytest tests/ -v
```

### Tests del modelo
```bash
python -m pytest tests/test_abb_model.py -v
```

### Tests de la API
```bash
python -m pytest tests/test_ninos_api.py -v
```

### Con cobertura
```bash
python -m pytest tests/ --cov=order_api --cov-report=html
```

## Validaciones

### Género
- Solo acepta: `M` o `F` (case-insensitive)
- Se convierte automáticamente a mayúsculas

### Identificación
- Debe ser un número entero positivo (> 0)
- Debe ser único en el árbol

### Nombre
- Mínimo 1 carácter
- Máximo 100 caracteres

## Códigos de Estado HTTP

| Código | Descripción |
|--------|-------------|
| 200    | Operación exitosa |
| 201    | Recurso creado |
| 400    | Solicitud inválida |
| 404    | Recurso no encontrado |
| 422    | Error de validación |

## Características Técnicas

### Patrón Singleton
El servicio `NinoService` implementa el patrón Singleton para mantener una única instancia del árbol en memoria.

### Validación con Pydantic
Todos los datos de entrada se validan automáticamente usando schemas Pydantic.

### Documentación Automática
FastAPI genera automáticamente documentación interactiva (Swagger UI y ReDoc).

### Tests Completos
- 13 tests unitarios del modelo
- 17 tests de integración de la API
- Cobertura completa de operaciones CRUD

## Complejidad Temporal

| Operación | Mejor Caso | Caso Promedio | Peor Caso |
|-----------|------------|---------------|-----------|
| Insertar  | O(log n)   | O(log n)      | O(n)      |
| Buscar    | O(log n)   | O(log n)      | O(n)      |
| Actualizar| O(log n)   | O(log n)      | O(n)      |
| Eliminar  | O(log n)   | O(log n)      | O(n)      |
| Recorrer  | O(n)       | O(n)          | O(n)      |

## Mejoras Futuras

- [ ] Persistencia en base de datos
- [ ] Autenticación y autorización
- [ ] Paginación en listados
- [ ] Búsqueda por nombre
- [ ] Balanceo automático del árbol (AVL)
- [ ] Exportar/Importar árbol (JSON)
- [ ] Visualización gráfica del árbol
- [ ] Métricas y estadísticas del árbol

## Autor

Proyecto educativo para Programación 3
