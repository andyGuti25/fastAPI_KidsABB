# Guía Rápida - ABB con FastAPI

## 🚀 Inicio Rápido

### 1. Iniciar el Servidor
```bash
cd "c:\Users\Andres Felipe\Programación 3\order_api"
python -m uvicorn order_api.main:app --reload --app-dir src
```

### 2. Acceder a la Documentación
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### 3. Probar la API

#### Opción A: Usar Swagger UI (Recomendado)
1. Abre http://localhost:8000/docs
2. Expande cualquier endpoint
3. Haz clic en "Try it out"
4. Ingresa los datos y haz clic en "Execute"

#### Opción B: Usar el Script de Demostración
```bash
python demo_api_abb.py
```

#### Opción C: Usar cURL

**Listar todos los niños:**
```bash
curl http://localhost:8000/api/v1/ninos/?recorrido=inorden
```

**Obtener un niño específico:**
```bash
curl http://localhost:8000/api/v1/ninos/105
```

**Crear un niño:**
```bash
curl -X POST http://localhost:8000/api/v1/ninos/ ^
  -H "Content-Type: application/json" ^
  -d "{\"identificacion\": 110, \"nombre\": \"Roberto\", \"genero\": \"M\"}"
```

**Actualizar un niño:**
```bash
curl -X PUT http://localhost:8000/api/v1/ninos/105 ^
  -H "Content-Type: application/json" ^
  -d "{\"nombre\": \"Maria Jose\"}"
```

**Eliminar un niño:**
```bash
curl -X DELETE http://localhost:8000/api/v1/ninos/101
```

## 📊 Datos de Ejemplo

El árbol incluye 7 niños pre-cargados:
- 101: Pedro (M)
- 103: Carlos (M)
- 104: Lucia (F)
- 105: Maria (F)
- 106: Juan (M)
- 107: Ana (F)
- 108: Sofia (F)

## 🧪 Ejecutar Tests

```bash
# Todos los tests
python -m pytest tests/ -v

# Solo tests del modelo
python -m pytest tests/test_abb_model.py -v

# Solo tests de la API
python -m pytest tests/test_ninos_api.py -v
```

## 📁 Archivos Importantes

- `README_ABB.md` - Documentación completa
- `RESUMEN_IMPLEMENTACION.md` - Resumen de la implementación
- `demo_api_abb.py` - Script de demostración
- `src/order_api/model/abb_nino.py` - Modelo del ABB
- `src/order_api/api/v1/endpoints/ninos.py` - Endpoints REST

## 🎯 Endpoints Disponibles

| Método | URL | Descripción |
|--------|-----|-------------|
| GET | `/api/v1/ninos/?recorrido=inorden` | Listar niños |
| GET | `/api/v1/ninos/{id}` | Obtener niño |
| POST | `/api/v1/ninos/` | Crear niño |
| PUT | `/api/v1/ninos/{id}` | Actualizar niño |
| DELETE | `/api/v1/ninos/{id}` | Eliminar niño |
| POST | `/api/v1/ninos/reiniciar` | Reiniciar árbol |

## 💡 Ejemplos Rápidos

### Ejemplo 1: Flujo CRUD Completo
```python
import requests

BASE_URL = "http://localhost:8000/api/v1/ninos"

# CREATE
response = requests.post(BASE_URL, json={
    "identificacion": 120,
    "nombre": "TestNino",
    "genero": "M"
})
print(response.json())

# READ
response = requests.get(f"{BASE_URL}/120")
print(response.json())

# UPDATE
response = requests.put(f"{BASE_URL}/120", json={
    "nombre": "TestNinoActualizado"
})
print(response.json())

# DELETE
response = requests.delete(f"{BASE_URL}/120")
print(response.json())
```

### Ejemplo 2: Listar en Diferentes Recorridos
```python
import requests

BASE_URL = "http://localhost:8000/api/v1/ninos"

# In-Orden (ordenado)
response = requests.get(f"{BASE_URL}/?recorrido=inorden")
print("In-Orden:", response.json()["ninos"])

# Pre-Orden
response = requests.get(f"{BASE_URL}/?recorrido=preorden")
print("Pre-Orden:", response.json()["ninos"])

# Post-Orden
response = requests.get(f"{BASE_URL}/?recorrido=postorden")
print("Post-Orden:", response.json()["ninos"])
```

## ⚠️ Notas Importantes

1. El servidor debe estar corriendo para usar la API
2. El árbol se inicializa automáticamente con datos de ejemplo
3. Los IDs deben ser únicos
4. El género solo acepta 'M' o 'F'
5. Use `/reiniciar` para restaurar los datos de ejemplo

## 🔗 Enlaces Útiles

- Documentación Swagger: http://localhost:8000/docs
- Documentación ReDoc: http://localhost:8000/redoc
- OpenAPI JSON: http://localhost:8000/openapi.json

## ✅ Verificación Rápida

Para verificar que todo funciona:

1. **Iniciar servidor**: `python -m uvicorn order_api.main:app --reload --app-dir src`
2. **Abrir navegador**: http://localhost:8000/docs
3. **Probar endpoint**: GET `/api/v1/ninos/?recorrido=inorden`
4. **Verificar respuesta**: Debe mostrar 7 niños ordenados por ID

¡Listo! 🎉
