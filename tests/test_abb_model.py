"""
Tests unitarios para el modelo ABB.
"""
import pytest
from order_api.model.abb_nino import ArbolBinarioNinos, NodoNino


class TestNodoNino:
    """Tests para la clase NodoNino."""
    
    def test_crear_nodo(self):
        """Test para crear un nodo."""
        nodo = NodoNino(105, "Maria", "F")
        assert nodo.identificacion == 105
        assert nodo.nombre == "Maria"
        assert nodo.genero == "F"
        assert nodo.izquierdo is None
        assert nodo.derecho is None
    
    def test_nodo_to_dict(self):
        """Test para convertir nodo a diccionario."""
        nodo = NodoNino(105, "Maria", "F")
        data = nodo.to_dict()
        assert data == {
            "identificacion": 105,
            "nombre": "Maria",
            "genero": "F"
        }


class TestArbolBinarioNinos:
    """Tests para la clase ArbolBinarioNinos."""
    
    def test_crear_arbol_vacio(self):
        """Test para crear un árbol vacío."""
        arbol = ArbolBinarioNinos()
        assert arbol.raiz is None
    
    def test_crear_nino_en_arbol_vacio(self):
        """Test para crear un niño en árbol vacío."""
        arbol = ArbolBinarioNinos()
        resultado = arbol.crear_nino(105, "Maria", "F")
        assert resultado["success"] is True
        assert arbol.raiz is not None
        assert arbol.raiz.identificacion == 105
    
    def test_crear_multiples_ninos(self):
        """Test para crear múltiples niños."""
        arbol = ArbolBinarioNinos()
        arbol.crear_nino(105, "Maria", "F")
        arbol.crear_nino(103, "Carlos", "M")
        arbol.crear_nino(107, "Ana", "F")
        
        assert arbol.raiz.identificacion == 105
        assert arbol.raiz.izquierdo.identificacion == 103
        assert arbol.raiz.derecho.identificacion == 107
    
    def test_crear_nino_duplicado(self):
        """Test para crear un niño con ID duplicado."""
        arbol = ArbolBinarioNinos()
        arbol.crear_nino(105, "Maria", "F")
        resultado = arbol.crear_nino(105, "Otro", "M")
        assert resultado["success"] is False
        assert "ya existe" in resultado["message"].lower()
    
    def test_leer_nino_existente(self):
        """Test para leer un niño existente."""
        arbol = ArbolBinarioNinos()
        arbol.crear_nino(105, "Maria", "F")
        arbol.crear_nino(103, "Carlos", "M")
        
        nodo = arbol.leer_nino(103)
        assert nodo is not None
        assert nodo.identificacion == 103
        assert nodo.nombre == "Carlos"
    
    def test_leer_nino_no_existente(self):
        """Test para leer un niño que no existe."""
        arbol = ArbolBinarioNinos()
        arbol.crear_nino(105, "Maria", "F")
        
        nodo = arbol.leer_nino(999)
        assert nodo is None
    
    def test_actualizar_nino_nombre(self):
        """Test para actualizar el nombre de un niño."""
        arbol = ArbolBinarioNinos()
        arbol.crear_nino(105, "Maria", "F")
        
        resultado = arbol.actualizar_nino(105, nuevo_nombre="Maria Jose")
        assert resultado["success"] is True
        
        nodo = arbol.leer_nino(105)
        assert nodo.nombre == "Maria Jose"
        assert nodo.genero == "F"
    
    def test_actualizar_nino_genero(self):
        """Test para actualizar el género de un niño."""
        arbol = ArbolBinarioNinos()
        arbol.crear_nino(105, "Maria", "F")
        
        resultado = arbol.actualizar_nino(105, nuevo_genero="M")
        assert resultado["success"] is True
        
        nodo = arbol.leer_nino(105)
        assert nodo.genero == "M"
    
    def test_actualizar_nino_no_existente(self):
        """Test para actualizar un niño que no existe."""
        arbol = ArbolBinarioNinos()
        resultado = arbol.actualizar_nino(999, nuevo_nombre="Test")
        assert resultado["success"] is False
    
    def test_podar_nino_sin_hijos(self):
        """Test para eliminar un niño sin hijos."""
        arbol = ArbolBinarioNinos()
        arbol.crear_nino(105, "Maria", "F")
        arbol.crear_nino(103, "Carlos", "M")
        
        resultado = arbol.podar_nino(103)
        assert resultado["success"] is True
        assert arbol.leer_nino(103) is None
    
    def test_podar_nino_con_un_hijo(self):
        """Test para eliminar un niño con un hijo."""
        arbol = ArbolBinarioNinos()
        arbol.crear_nino(105, "Maria", "F")
        arbol.crear_nino(103, "Carlos", "M")
        arbol.crear_nino(101, "Pedro", "M")
        
        arbol.podar_nino(103)
        assert arbol.leer_nino(103) is None
        assert arbol.leer_nino(101) is not None
    
    def test_podar_nino_con_dos_hijos(self):
        """Test para eliminar un niño con dos hijos."""
        arbol = ArbolBinarioNinos()
        arbol.crear_nino(105, "Maria", "F")
        arbol.crear_nino(103, "Carlos", "M")
        arbol.crear_nino(107, "Ana", "F")
        arbol.crear_nino(101, "Pedro", "M")
        arbol.crear_nino(104, "Lucia", "F")
        
        arbol.podar_nino(103)
        assert arbol.leer_nino(103) is None
        assert arbol.leer_nino(101) is not None
        assert arbol.leer_nino(104) is not None
    
    def test_podar_nino_no_existente(self):
        """Test para eliminar un niño que no existe."""
        arbol = ArbolBinarioNinos()
        resultado = arbol.podar_nino(999)
        assert resultado["success"] is False
    
    def test_listar_inorden(self):
        """Test para listar niños en orden."""
        arbol = ArbolBinarioNinos()
        arbol.crear_nino(105, "Maria", "F")
        arbol.crear_nino(103, "Carlos", "M")
        arbol.crear_nino(107, "Ana", "F")
        arbol.crear_nino(101, "Pedro", "M")
        
        ninos = arbol.listar_inorden()
        ids = [nino["identificacion"] for nino in ninos]
        assert ids == [101, 103, 105, 107]
    
    def test_listar_preorden(self):
        """Test para listar niños en pre-orden."""
        arbol = ArbolBinarioNinos()
        arbol.crear_nino(105, "Maria", "F")
        arbol.crear_nino(103, "Carlos", "M")
        arbol.crear_nino(107, "Ana", "F")
        
        ninos = arbol.listar_preorden()
        ids = [nino["identificacion"] for nino in ninos]
        assert ids == [105, 103, 107]
    
    def test_listar_postorden(self):
        """Test para listar niños en post-orden."""
        arbol = ArbolBinarioNinos()
        arbol.crear_nino(105, "Maria", "F")
        arbol.crear_nino(103, "Carlos", "M")
        arbol.crear_nino(107, "Ana", "F")
        
        ninos = arbol.listar_postorden()
        ids = [nino["identificacion"] for nino in ninos]
        assert ids == [103, 107, 105]
    
    def test_estructura_arbol_completo(self):
        """Test para verificar la estructura completa del árbol."""
        arbol = ArbolBinarioNinos()
        arbol.crear_nino(105, "Maria", "F")
        arbol.crear_nino(103, "Carlos", "M")
        arbol.crear_nino(107, "Ana", "F")
        arbol.crear_nino(101, "Pedro", "M")
        arbol.crear_nino(104, "Lucia", "F")
        arbol.crear_nino(106, "Juan", "M")
        arbol.crear_nino(108, "Sofia", "F")
        
        # Verificar estructura
        assert arbol.raiz.identificacion == 105
        assert arbol.raiz.izquierdo.identificacion == 103
        assert arbol.raiz.derecho.identificacion == 107
        assert arbol.raiz.izquierdo.izquierdo.identificacion == 101
        assert arbol.raiz.izquierdo.derecho.identificacion == 104
        assert arbol.raiz.derecho.izquierdo.identificacion == 106
        assert arbol.raiz.derecho.derecho.identificacion == 108
