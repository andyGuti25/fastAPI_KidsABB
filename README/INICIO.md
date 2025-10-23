# 🚀 Inicio Rápido - ABB con FastAPI

## ✅ Implementación Completada

Se ha implementado exitosamente un **Árbol Binario de Búsqueda (ABB)** con API REST usando **FastAPI**.

## 📋 Archivos Principales

| Archivo | Descripción |
|---------|-------------|
| `INICIO.md` | Este archivo - Guía de inicio |
| `GUIA_RAPIDA.md` | Comandos y ejemplos rápidos |
| `README_ABB.md` | Documentación completa del ABB |
| `RESUMEN_IMPLEMENTACION.md` | Resumen de la implementación |
| `ESTRUCTURA_COMPLETA.txt` | Estructura detallada del proyecto |
| `demo_api_abb.py` | Script de demostración automática |
| `ejemplos_uso.py` | Ejemplos prácticos de uso |

## 🎯 Pasos para Empezar

### Paso 1: Iniciar el Servidor

Abre una terminal en la carpeta del proyecto y ejecuta:

```bash
python -m uvicorn order_api.main:app --reload --app-dir src
```

Deberías ver:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Paso 2: Abrir la Documentación

Abre tu navegador y ve a:

**http://localhost:8000/docs**

Verás la interfaz Swagger UI con todos los endpoints disponibles.

### Paso 3: Probar la API

#### Opción A: Usar Swagger UI (Más Fácil)

1. En http://localhost:8000/docs
2. Haz clic en **GET /api/v1/ninos/**
3. Haz clic en **"Try it out"**
4. Deja el parámetro `recorrido` como `inorden`
5. Haz clic en **"Execute"**
6. Verás la respuesta con 7 niños pre-cargados

#### Opción B: Ejecutar Script de Demostración

En otra terminal (manteniendo el servidor corriendo):

```bash
python demo_api_abb.py
```

Este script ejecutará automáticamente todas las operaciones CRUD.

#### Opción C: Ejecutar Ejemplos Interactivos

```bash
python ejemplos_uso.py
```

Este script muestra 10 ejemplos prácticos de uso de la API.

## 🧪 Ejecutar Tests

Para verificar que todo funciona correctamente:

```bash
# Todos los tests
python -m pytest tests/ -v

# Solo tests del modelo
python -m pytest tests/test_abb_model.py -v

# Solo tests de la API
python -m pytest tests/test_ninos_api.py -v
```

## 📊 Datos Pre-cargados

El árbol incluye 7 niños de ejemplo:

| ID  | Nombre | Género |
|-----|--------|--------|
| 101 | Pedro  | M      |
| 103 | Carlos | M      |
| 104 | Lucia  | F      |
| 105 | Maria  | F      |
| 106 | Juan   | M      |
| 107 | Ana    | F      |
| 108 | Sofia  | F      |

## 🎮 Prueba Rápida con cURL

### Listar todos los niños:
```bash
curl http://localhost:8000/api/v1/ninos/?recorrido=inorden
```

### Obtener un niño específico:
```bash
curl http://localhost:8000/api/v1/ninos/105
```

### Crear un niño:
```bash
curl -X POST http://localhost:8000/api/v1/ninos/ ^
  -H "Content-Type: application/json" ^
  -d "{\"identificacion\": 110, \"nombre\": \"Roberto\", \"genero\": \"M\"}"
```

### Actualizar un niño:
```bash
curl -X PUT http://localhost:8000/api/v1/ninos/105 ^
  -H "Content-Type: application/json" ^
  -d "{\"nombre\": \"Maria Jose\"}"
```

### Eliminar un niño:
```bash
curl -X DELETE http://localhost:8000/api/v1/ninos/101
```

## 📚 Documentación Adicional

### Para Aprender Más:

1. **README_ABB.md** - Documentación completa con:
   - Arquitectura del proyecto
   - Descripción de todos los endpoints
   - Ejemplos detallados
   - Información técnica

2. **GUIA_RAPIDA.md** - Comandos y ejemplos rápidos

3. **RESUMEN_IMPLEMENTACION.md** - Resumen de la implementación

4. **ESTRUCTURA_COMPLETA.txt** - Estructura detallada del proyecto

### Documentación Interactiva:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🎯 Endpoints Disponibles

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/v1/ninos/?recorrido=inorden` | Listar niños |
| GET | `/api/v1/ninos/{id}` | Obtener un niño |
| POST | `/api/v1/ninos/` | Crear un niño |
| PUT | `/api/v1/ninos/{id}` | Actualizar un niño |
| DELETE | `/api/v1/ninos/{id}` | Eliminar un niño |
| POST | `/api/v1/ninos/reiniciar` | Reiniciar árbol |

## 💡 Ejemplos Rápidos

### Python con requests:

```python
import requests

BASE_URL = "http://localhost:8000/api/v1/ninos"

# Listar todos
response = requests.get(f"{BASE_URL}/?recorrido=inorden")
print(response.json())

# Obtener uno
response = requests.get(f"{BASE_URL}/105")
print(response.json())

# Crear uno
response = requests.post(BASE_URL, json={
    "identificacion": 120,
    "nombre": "Test",
    "genero": "M"
})
print(response.json())
```

### JavaScript con fetch:

```javascript
// Listar todos
fetch('http://localhost:8000/api/v1/ninos/?recorrido=inorden')
  .then(response => response.json())
  .then(data => console.log(data));

// Crear uno
fetch('http://localhost:8000/api/v1/ninos/', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    identificacion: 120,
    nombre: 'Test',
    genero: 'M'
  })
})
  .then(response => response.json())
  .then(data => console.log(data));
```

## ❓ Solución de Problemas

### El servidor no inicia:

```bash
# Verifica que uvicorn esté instalado
pip install -r requirements.txt

# Intenta con python -m
python -m uvicorn order_api.main:app --reload --app-dir src
```

### Error "Connection refused":

- Asegúrate de que el servidor esté corriendo
- Verifica que esté en el puerto 8000
- Intenta con http://127.0.0.1:8000 en lugar de localhost

### Los tests fallan:

```bash
# Reinstala las dependencias
pip install -r requirements.txt

# Ejecuta los tests con más detalle
python -m pytest tests/ -v -s
```

## 🎉 ¡Listo para Usar!

Tu implementación del ABB con FastAPI está completa y funcionando. 

**Próximos pasos sugeridos:**

1. ✅ Explora la documentación en http://localhost:8000/docs
2. ✅ Ejecuta `python demo_api_abb.py` para ver todas las funcionalidades
3. ✅ Ejecuta `python ejemplos_uso.py` para ver ejemplos prácticos
4. ✅ Lee `README_ABB.md` para entender la arquitectura
5. ✅ Ejecuta los tests con `python -m pytest tests/ -v`

## 📞 Recursos

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health
- **Documentación FastAPI**: https://fastapi.tiangolo.com/

---

**¡Disfruta tu ABB con FastAPI! 🌳🚀**
