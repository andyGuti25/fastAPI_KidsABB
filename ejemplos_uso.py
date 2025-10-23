"""
Ejemplos prácticos de uso de la API del ABB.
Asegúrate de tener el servidor corriendo:
    python -m uvicorn order_api.main:app --reload --app-dir src
"""
import requests
import json

BASE_URL = "http://localhost:8000/api/v1/ninos"


def ejemplo_1_listar_todos():
    """Ejemplo 1: Listar todos los niños en orden."""
    print("\n" + "="*60)
    print("EJEMPLO 1: Listar todos los niños (In-Orden)")
    print("="*60)
    
    response = requests.get(f"{BASE_URL}/?recorrido=inorden")
    data = response.json()
    
    print(f"Total de niños: {data['total']}")
    print(f"Tipo de recorrido: {data['recorrido']}")
    print("\nNiños:")
    for nino in data['ninos']:
        print(f"  - ID: {nino['identificacion']}, Nombre: {nino['nombre']}, Género: {nino['genero']}")


def ejemplo_2_buscar_nino():
    """Ejemplo 2: Buscar un niño específico."""
    print("\n" + "="*60)
    print("EJEMPLO 2: Buscar un niño específico")
    print("="*60)
    
    id_buscar = 105
    response = requests.get(f"{BASE_URL}/{id_buscar}")
    
    if response.status_code == 200:
        nino = response.json()
        print(f"Niño encontrado:")
        print(f"  ID: {nino['identificacion']}")
        print(f"  Nombre: {nino['nombre']}")
        print(f"  Género: {nino['genero']}")
    else:
        print(f"Niño con ID {id_buscar} no encontrado")


def ejemplo_3_crear_nino():
    """Ejemplo 3: Crear un nuevo niño."""
    print("\n" + "="*60)
    print("EJEMPLO 3: Crear un nuevo niño")
    print("="*60)
    
    nuevo_nino = {
        "identificacion": 150,
        "nombre": "Roberto",
        "genero": "M"
    }
    
    print(f"Creando niño: {json.dumps(nuevo_nino, indent=2)}")
    response = requests.post(BASE_URL, json=nuevo_nino)
    
    if response.status_code == 201:
        print("✓ Niño creado exitosamente")
        print(f"  Respuesta: {response.json()}")
    else:
        print(f"✗ Error al crear niño: {response.json()}")


def ejemplo_4_actualizar_nino():
    """Ejemplo 4: Actualizar un niño existente."""
    print("\n" + "="*60)
    print("EJEMPLO 4: Actualizar un niño")
    print("="*60)
    
    id_actualizar = 103
    datos_actualizacion = {
        "nombre": "Carlos Alberto"
    }
    
    print(f"Actualizando niño ID {id_actualizar}")
    print(f"Nuevos datos: {json.dumps(datos_actualizacion, indent=2)}")
    
    response = requests.put(f"{BASE_URL}/{id_actualizar}", json=datos_actualizacion)
    
    if response.status_code == 200:
        print("✓ Niño actualizado exitosamente")
        
        # Verificar actualización
        response_verificar = requests.get(f"{BASE_URL}/{id_actualizar}")
        nino = response_verificar.json()
        print(f"  Nuevo nombre: {nino['nombre']}")
    else:
        print(f"✗ Error al actualizar: {response.json()}")


def ejemplo_5_eliminar_nino():
    """Ejemplo 5: Eliminar un niño."""
    print("\n" + "="*60)
    print("EJEMPLO 5: Eliminar un niño")
    print("="*60)
    
    id_eliminar = 150  # El que creamos en ejemplo 3
    
    print(f"Eliminando niño ID {id_eliminar}")
    response = requests.delete(f"{BASE_URL}/{id_eliminar}")
    
    if response.status_code == 200:
        print("✓ Niño eliminado exitosamente")
        
        # Verificar eliminación
        response_verificar = requests.get(f"{BASE_URL}/{id_eliminar}")
        if response_verificar.status_code == 404:
            print("  Verificado: El niño ya no existe")
    else:
        print(f"✗ Error al eliminar: {response.json()}")


def ejemplo_6_recorridos():
    """Ejemplo 6: Diferentes tipos de recorridos."""
    print("\n" + "="*60)
    print("EJEMPLO 6: Diferentes tipos de recorridos")
    print("="*60)
    
    recorridos = ['inorden', 'preorden', 'postorden']
    
    for recorrido in recorridos:
        response = requests.get(f"{BASE_URL}/?recorrido={recorrido}")
        data = response.json()
        
        print(f"\n{recorrido.upper()}:")
        ids = [nino['identificacion'] for nino in data['ninos']]
        print(f"  Orden de IDs: {' → '.join(map(str, ids))}")


def ejemplo_7_validaciones():
    """Ejemplo 7: Probar validaciones."""
    print("\n" + "="*60)
    print("EJEMPLO 7: Probar validaciones")
    print("="*60)
    
    # Intentar crear con género inválido
    print("\n1. Intentar crear con género inválido:")
    nino_invalido = {
        "identificacion": 200,
        "nombre": "Test",
        "genero": "X"  # Inválido
    }
    response = requests.post(BASE_URL, json=nino_invalido)
    print(f"   Status: {response.status_code}")
    print(f"   Esperado: 422 (Validation Error)")
    
    # Intentar crear duplicado
    print("\n2. Intentar crear ID duplicado:")
    nino_duplicado = {
        "identificacion": 105,  # Ya existe
        "nombre": "Otro",
        "genero": "M"
    }
    response = requests.post(BASE_URL, json=nino_duplicado)
    print(f"   Status: {response.status_code}")
    print(f"   Mensaje: {response.json()['detail']}")
    
    # Intentar actualizar sin datos
    print("\n3. Intentar actualizar sin datos:")
    response = requests.put(f"{BASE_URL}/105", json={})
    print(f"   Status: {response.status_code}")
    print(f"   Mensaje: {response.json()['detail']}")


def ejemplo_8_reiniciar():
    """Ejemplo 8: Reiniciar el árbol."""
    print("\n" + "="*60)
    print("EJEMPLO 8: Reiniciar el árbol")
    print("="*60)
    
    print("Reiniciando árbol con datos de ejemplo...")
    response = requests.post(f"{BASE_URL}/reiniciar")
    
    if response.status_code == 200:
        print("✓ Árbol reiniciado exitosamente")
        
        # Verificar
        response_listar = requests.get(f"{BASE_URL}/?recorrido=inorden")
        total = response_listar.json()['total']
        print(f"  Total de niños después de reiniciar: {total}")


def ejemplo_9_flujo_completo():
    """Ejemplo 9: Flujo CRUD completo."""
    print("\n" + "="*60)
    print("EJEMPLO 9: Flujo CRUD completo")
    print("="*60)
    
    id_test = 999
    
    # CREATE
    print("\n1. CREATE:")
    nuevo = {
        "identificacion": id_test,
        "nombre": "TestCompleto",
        "genero": "F"
    }
    response = requests.post(BASE_URL, json=nuevo)
    print(f"   Creado: {response.status_code == 201}")
    
    # READ
    print("\n2. READ:")
    response = requests.get(f"{BASE_URL}/{id_test}")
    if response.status_code == 200:
        print(f"   Encontrado: {response.json()['nombre']}")
    
    # UPDATE
    print("\n3. UPDATE:")
    response = requests.put(f"{BASE_URL}/{id_test}", json={"nombre": "TestActualizado"})
    print(f"   Actualizado: {response.status_code == 200}")
    
    # READ (verificar)
    response = requests.get(f"{BASE_URL}/{id_test}")
    if response.status_code == 200:
        print(f"   Nuevo nombre: {response.json()['nombre']}")
    
    # DELETE
    print("\n4. DELETE:")
    response = requests.delete(f"{BASE_URL}/{id_test}")
    print(f"   Eliminado: {response.status_code == 200}")
    
    # READ (verificar eliminación)
    response = requests.get(f"{BASE_URL}/{id_test}")
    print(f"   Ya no existe: {response.status_code == 404}")


def ejemplo_10_estadisticas():
    """Ejemplo 10: Obtener estadísticas del árbol."""
    print("\n" + "="*60)
    print("EJEMPLO 10: Estadísticas del árbol")
    print("="*60)
    
    response = requests.get(f"{BASE_URL}/?recorrido=inorden")
    data = response.json()
    
    print(f"Total de niños: {data['total']}")
    
    # Contar por género
    ninos = data['ninos']
    masculinos = sum(1 for n in ninos if n['genero'] == 'M')
    femeninos = sum(1 for n in ninos if n['genero'] == 'F')
    
    print(f"Masculinos: {masculinos}")
    print(f"Femeninos: {femeninos}")
    
    # ID mínimo y máximo
    ids = [n['identificacion'] for n in ninos]
    print(f"ID mínimo: {min(ids)}")
    print(f"ID máximo: {max(ids)}")


def main():
    """Ejecuta todos los ejemplos."""
    print("\n" + "="*60)
    print("  EJEMPLOS DE USO - API ABB")
    print("="*60)
    print("\nAsegúrate de que el servidor esté corriendo:")
    print("  python -m uvicorn order_api.main:app --reload --app-dir src")
    print("\nPresiona Enter para continuar...")
    input()
    
    try:
        # Verificar que el servidor esté corriendo
        requests.get("http://localhost:8000/health", timeout=2)
        
        ejemplo_1_listar_todos()
        ejemplo_2_buscar_nino()
        ejemplo_3_crear_nino()
        ejemplo_4_actualizar_nino()
        ejemplo_5_eliminar_nino()
        ejemplo_6_recorridos()
        ejemplo_7_validaciones()
        ejemplo_8_reiniciar()
        ejemplo_9_flujo_completo()
        ejemplo_10_estadisticas()
        
        print("\n" + "="*60)
        print("  TODOS LOS EJEMPLOS COMPLETADOS")
        print("="*60)
        print("\nPara más información, visita:")
        print("  - Swagger UI: http://localhost:8000/docs")
        print("  - README_ABB.md")
        print("="*60 + "\n")
        
    except requests.exceptions.ConnectionError:
        print("\n[ERROR] No se pudo conectar al servidor.")
        print("Inicia el servidor con:")
        print("  python -m uvicorn order_api.main:app --reload --app-dir src\n")
    except Exception as e:
        print(f"\n[ERROR] {e}\n")


if __name__ == "__main__":
    main()
