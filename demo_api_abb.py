"""
Script for demonstrating the API REST of the ABB.
Make sure the server is running before executing this script:
    uvicorn order_api.main:app --reload --app-dir src
"""
import requests
import json

BASE_URL = "http://localhost:8000/api/v1/ninos"


def print_section(title):
    """Imprime un título de sección."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)


def print_response(response):
    """Imprime la respuesta de la API."""
    print(f"Status: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except:
        print(f"Response: {response.text}")


def main():
    print("\n" + "=" * 60)
    print("  DEMOSTRACION API REST - ARBOL BINARIO DE BUSQUEDA")
    print("=" * 60)
    
    # 1. Listar niños iniciales (in-orden)
    print_section("1. LISTAR NINOS INICIALES (In-Orden)")
    response = requests.get(f"{BASE_URL}/?recorrido=inorden")
    print_response(response)
    
    # 2. Obtener un niño específico
    print_section("2. OBTENER NINO (ID: 105)")
    response = requests.get(f"{BASE_URL}/105")
    print_response(response)
    
    # 3. Crear un nuevo niño
    print_section("3. CREAR NUEVO NINO")
    nuevo_nino = {
        "identificacion": 110,
        "nombre": "Roberto",
        "genero": "M"
    }
    print(f"Datos: {json.dumps(nuevo_nino, indent=2, ensure_ascii=False)}")
    response = requests.post(BASE_URL, json=nuevo_nino)
    print_response(response)
    
    # 4. Verificar que se creó
    print_section("4. VERIFICAR CREACION (ID: 110)")
    response = requests.get(f"{BASE_URL}/110")
    print_response(response)
    
    # 5. Actualizar un niño
    print_section("5. ACTUALIZAR NINO (ID: 103)")
    update_data = {
        "nombre": "Carlos Alberto",
        "genero": "M"
    }
    print(f"Datos: {json.dumps(update_data, indent=2, ensure_ascii=False)}")
    response = requests.put(f"{BASE_URL}/103", json=update_data)
    print_response(response)
    
    # 6. Verificar actualización
    print_section("6. VERIFICAR ACTUALIZACION (ID: 103)")
    response = requests.get(f"{BASE_URL}/103")
    print_response(response)
    
    # 7. Listar niños (pre-orden)
    print_section("7. LISTAR NINOS (Pre-Orden)")
    response = requests.get(f"{BASE_URL}/?recorrido=preorden")
    print_response(response)
    
    # 8. Listar niños (post-orden)
    print_section("8. LISTAR NINOS (Post-Orden)")
    response = requests.get(f"{BASE_URL}/?recorrido=postorden")
    print_response(response)
    
    # 9. Eliminar un niño
    print_section("9. ELIMINAR NINO (ID: 101)")
    response = requests.delete(f"{BASE_URL}/101")
    print_response(response)
    
    # 10. Verificar eliminación
    print_section("10. VERIFICAR ELIMINACION (ID: 101)")
    response = requests.get(f"{BASE_URL}/101")
    print_response(response)
    
    # 11. Listar niños después de eliminación
    print_section("11. LISTAR NINOS DESPUES DE ELIMINACION")
    response = requests.get(f"{BASE_URL}/?recorrido=inorden")
    print_response(response)
    
    # 12. Intentar crear niño duplicado (debe fallar)
    print_section("12. INTENTAR CREAR NINO DUPLICADO (debe fallar)")
    nino_duplicado = {
        "identificacion": 105,
        "nombre": "Otro",
        "genero": "F"
    }
    print(f"Datos: {json.dumps(nino_duplicado, indent=2, ensure_ascii=False)}")
    response = requests.post(BASE_URL, json=nino_duplicado)
    print_response(response)
    
    # 13. Reiniciar árbol
    print_section("13. REINICIAR ARBOL")
    response = requests.post(f"{BASE_URL}/reiniciar")
    print_response(response)
    
    # 14. Verificar reinicio
    print_section("14. VERIFICAR REINICIO")
    response = requests.get(f"{BASE_URL}/?recorrido=inorden")
    print_response(response)
    
    print("\n" + "=" * 60)
    print("  DEMOSTRACION COMPLETADA")
    print("=" * 60)
    print("\nPara ver la documentación interactiva:")
    print("  - Swagger UI: http://localhost:8000/docs")
    print("  - ReDoc: http://localhost:8000/redoc")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("\n[ERROR] No se pudo conectar al servidor.")
        print("Asegurate de que el servidor este corriendo:")
        print("  uvicorn order_api.main:app --reload --app-dir src\n")
    except Exception as e:
        print(f"\n[ERROR] {e}\n")
