"""
Tests para la API de niños con ABB.
"""
import pytest
from fastapi.testclient import TestClient
from order_api.main import app

client = TestClient(app)


class TestNinosAPI:
    """Tests para los endpoints de niños."""
    
    def setup_method(self):
        """Reinicia el árbol antes de cada test."""
        client.post("/api/v1/ninos/reiniciar")
    
    def test_listar_ninos_inorden(self):
        """Test para listar niños en orden."""
        response = client.get("/api/v1/ninos/?recorrido=inorden")
        assert response.status_code == 200
        data = response.json()
        assert data["recorrido"] == "inorden"
        assert data["total"] == 7
        assert len(data["ninos"]) == 7
        # Verificar que están ordenados por ID
        ids = [nino["identificacion"] for nino in data["ninos"]]
        assert ids == sorted(ids)
    
    def test_listar_ninos_preorden(self):
        """Test para listar niños en pre-orden."""
        response = client.get("/api/v1/ninos/?recorrido=preorden")
        assert response.status_code == 200
        data = response.json()
        assert data["recorrido"] == "preorden"
        assert data["total"] == 7
    
    def test_listar_ninos_postorden(self):
        """Test para listar niños en post-orden."""
        response = client.get("/api/v1/ninos/?recorrido=postorden")
        assert response.status_code == 200
        data = response.json()
        assert data["recorrido"] == "postorden"
        assert data["total"] == 7
    
    def test_obtener_nino_existente(self):
        """Test para obtener un niño existente."""
        response = client.get("/api/v1/ninos/103")
        assert response.status_code == 200
        data = response.json()
        assert data["identificacion"] == 103
        assert data["nombre"] == "Carlos"
        assert data["genero"] == "M"
    
    def test_obtener_nino_no_existente(self):
        """Test para obtener un niño que no existe."""
        response = client.get("/api/v1/ninos/999")
        assert response.status_code == 404
        assert "no encontrado" in response.json()["detail"].lower()
    
    def test_crear_nino_exitoso(self):
        """Test para crear un niño exitosamente."""
        nuevo_nino = {
            "identificacion": 110,
            "nombre": "Roberto",
            "genero": "M"
        }
        response = client.post("/api/v1/ninos/", json=nuevo_nino)
        assert response.status_code == 201
        data = response.json()
        assert data["success"] is True
        
        # Verificar que se creó
        response = client.get("/api/v1/ninos/110")
        assert response.status_code == 200
        assert response.json()["nombre"] == "Roberto"
    
    def test_crear_nino_duplicado(self):
        """Test para crear un niño con ID duplicado."""
        nuevo_nino = {
            "identificacion": 105,  # Ya existe
            "nombre": "Otro",
            "genero": "M"
        }
        response = client.post("/api/v1/ninos/", json=nuevo_nino)
        assert response.status_code == 400
        assert "ya existe" in response.json()["detail"].lower()
    
    def test_crear_nino_genero_invalido(self):
        """Test para crear un niño con género inválido."""
        nuevo_nino = {
            "identificacion": 120,
            "nombre": "Test",
            "genero": "X"  # Inválido
        }
        response = client.post("/api/v1/ninos/", json=nuevo_nino)
        assert response.status_code == 422
    
    def test_actualizar_nino_nombre(self):
        """Test para actualizar el nombre de un niño."""
        update_data = {
            "nombre": "Carlos Alberto"
        }
        response = client.put("/api/v1/ninos/103", json=update_data)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        
        # Verificar actualización
        response = client.get("/api/v1/ninos/103")
        assert response.json()["nombre"] == "Carlos Alberto"
    
    def test_actualizar_nino_genero(self):
        """Test para actualizar el género de un niño."""
        update_data = {
            "genero": "F"
        }
        response = client.put("/api/v1/ninos/103", json=update_data)
        assert response.status_code == 200
        
        # Verificar actualización
        response = client.get("/api/v1/ninos/103")
        assert response.json()["genero"] == "F"
    
    def test_actualizar_nino_completo(self):
        """Test para actualizar nombre y género."""
        update_data = {
            "nombre": "Carlos Jose",
            "genero": "M"
        }
        response = client.put("/api/v1/ninos/103", json=update_data)
        assert response.status_code == 200
        
        # Verificar actualización
        response = client.get("/api/v1/ninos/103")
        data = response.json()
        assert data["nombre"] == "Carlos Jose"
        assert data["genero"] == "M"
    
    def test_actualizar_nino_no_existente(self):
        """Test para actualizar un niño que no existe."""
        update_data = {
            "nombre": "Test"
        }
        response = client.put("/api/v1/ninos/999", json=update_data)
        assert response.status_code == 404
    
    def test_actualizar_sin_datos(self):
        """Test para actualizar sin proporcionar datos."""
        update_data = {}
        response = client.put("/api/v1/ninos/103", json=update_data)
        assert response.status_code == 400
    
    def test_eliminar_nino_existente(self):
        """Test para eliminar un niño existente."""
        response = client.delete("/api/v1/ninos/101")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        
        # Verificar que se eliminó
        response = client.get("/api/v1/ninos/101")
        assert response.status_code == 404
    
    def test_eliminar_nino_no_existente(self):
        """Test para eliminar un niño que no existe."""
        response = client.delete("/api/v1/ninos/999")
        assert response.status_code == 404
    
    def test_reiniciar_arbol(self):
        """Test para reiniciar el árbol."""
        # Eliminar algunos niños
        client.delete("/api/v1/ninos/101")
        client.delete("/api/v1/ninos/103")
        
        # Reiniciar
        response = client.post("/api/v1/ninos/reiniciar")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        
        # Verificar que los niños volvieron
        response = client.get("/api/v1/ninos/?recorrido=inorden")
        assert response.json()["total"] == 7
    
    def test_flujo_completo_crud(self):
        """Test del flujo completo CRUD."""
        # 1. Crear
        nuevo_nino = {
            "identificacion": 150,
            "nombre": "TestNino",
            "genero": "M"
        }
        response = client.post("/api/v1/ninos/", json=nuevo_nino)
        assert response.status_code == 201
        
        # 2. Leer
        response = client.get("/api/v1/ninos/150")
        assert response.status_code == 200
        assert response.json()["nombre"] == "TestNino"
        
        # 3. Actualizar
        update_data = {"nombre": "TestNinoActualizado"}
        response = client.put("/api/v1/ninos/150", json=update_data)
        assert response.status_code == 200
        
        response = client.get("/api/v1/ninos/150")
        assert response.json()["nombre"] == "TestNinoActualizado"
        
        # 4. Eliminar
        response = client.delete("/api/v1/ninos/150")
        assert response.status_code == 200
        
        response = client.get("/api/v1/ninos/150")
        assert response.status_code == 404
