"""
Service for managing the business logic of the children's BST.
"""
from typing import Optional
from order_api.model.abb_nino import ArbolBinarioNinos, NodoNino


class NinoService:
    """Singleton service for managing the children's tree."""
    
    _instance: Optional['NinoService'] = None
    _arbol: Optional[ArbolBinarioNinos] = None
    
    def __new__(cls):
        """Singleton pattern implementation."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._arbol = ArbolBinarioNinos()
            cls._instance._inicializar_datos_ejemplo()
        return cls._instance
    
    def _inicializar_datos_ejemplo(self):
        """Initializes the tree with sample data."""
        datos_ejemplo = [
            (105, "Maria", "F"),
            (103, "Carlos", "M"),
            (107, "Ana", "F"),
            (101, "Pedro", "M"),
            (104, "Lucia", "F"),
            (106, "Juan", "M"),
            (108, "Sofia", "F")
        ]
        for id_nino, nombre, genero in datos_ejemplo:
            self._arbol.crear_nino(id_nino, nombre, genero)
    
    def crear_nino(self, identificacion: int, nombre: str, genero: str) -> dict:
        """Creates a new child in the tree."""
        return self._arbol.crear_nino(identificacion, nombre, genero)
    
    def obtener_nino(self, identificacion: int) -> Optional[dict]:
        """Gets a child by their ID."""
        nodo = self._arbol.leer_nino(identificacion)
        if nodo:
            return nodo.to_dict()
        return None
    
    def actualizar_nino(
        self, 
        identificacion: int, 
        nombre: Optional[str] = None, 
        genero: Optional[str] = None
    ) -> dict:
        """Updates a child's information."""
        return self._arbol.actualizar_nino(identificacion, nombre, genero)
    
    def eliminar_nino(self, identificacion: int) -> dict:
        """Deletes a child from the tree."""
        return self._arbol.podar_nino(identificacion)
    
    def listar_ninos_inorden(self) -> list[dict]:
        """Lists all children in ascending order by ID."""
        return self._arbol.listar_inorden()
    
    def listar_ninos_preorden(self) -> list[dict]:
        """Lists all children in pre-order."""
        return self._arbol.listar_preorden()
    
    def listar_ninos_postorden(self) -> list[dict]:
        """Lists all children in post-order."""
        return self._arbol.listar_postorden()
    
    def reiniciar_arbol(self) -> dict:
        """Resets the tree with sample data."""
        self._arbol = ArbolBinarioNinos()
        self._inicializar_datos_ejemplo()
        return {"success": True, "message": "Tree reset with sample data"}
