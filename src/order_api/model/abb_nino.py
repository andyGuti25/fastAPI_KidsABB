"""
Binary Search Tree model for managing children.
"""
from typing import Optional


class NodoNino:
    """Binary tree node representing a child."""
    
    def __init__(self, identificacion: int, nombre: str, genero: str):
        self.identificacion = identificacion
        self.nombre = nombre
        self.genero = genero
        self.izquierdo: Optional['NodoNino'] = None
        self.derecho: Optional['NodoNino'] = None
    
    def to_dict(self) -> dict:
        """Converts the node to a dictionary."""
        return {
            "identificacion": self.identificacion,
            "nombre": self.nombre,
            "genero": self.genero
        }


class ArbolBinarioNinos:
    """Binary Search Tree for managing children."""
    
    def __init__(self):
        self.raiz: Optional[NodoNino] = None
    
    def crear_nino(self, identificacion: int, nombre: str, genero: str) -> dict:
        """Creates a new child in the tree."""
        nuevo = NodoNino(identificacion, nombre, genero)
        if self.raiz is None:
            self.raiz = nuevo
            return {"success": True, "message": "Child created successfully"}
        else:
            return self._insertar(self.raiz, nuevo)
    
    def _insertar(self, nodo: NodoNino, nuevo: NodoNino) -> dict:
        """Inserts a node into the tree recursively."""
        if nuevo.identificacion < nodo.identificacion:
            if nodo.izquierdo is None:
                nodo.izquierdo = nuevo
                return {"success": True, "message": "Child created successfully"}
            else:
                return self._insertar(nodo.izquierdo, nuevo)
        elif nuevo.identificacion > nodo.identificacion:
            if nodo.derecho is None:
                nodo.derecho = nuevo
                return {"success": True, "message": "Child created successfully"}
            else:
                return self._insertar(nodo.derecho, nuevo)
        else:
            return {"success": False, "message": "ID already exists"}
    
    def leer_nino(self, identificacion: int) -> Optional[NodoNino]:
        """Searches for a child by their ID."""
        return self._buscar(self.raiz, identificacion)
    
    def _buscar(self, nodo: Optional[NodoNino], identificacion: int) -> Optional[NodoNino]:
        """Searches for a node recursively."""
        if nodo is None:
            return None
        if identificacion == nodo.identificacion:
            return nodo
        elif identificacion < nodo.identificacion:
            return self._buscar(nodo.izquierdo, identificacion)
        else:
            return self._buscar(nodo.derecho, identificacion)
    
    def actualizar_nino(
        self, 
        identificacion: int, 
        nuevo_nombre: Optional[str] = None, 
        nuevo_genero: Optional[str] = None
    ) -> dict:
        """Updates a child's information."""
        nodo = self.leer_nino(identificacion)
        if nodo:
            if nuevo_nombre:
                nodo.nombre = nuevo_nombre
            if nuevo_genero:
                nodo.genero = nuevo_genero
            return {"success": True, "message": "Child updated successfully"}
        else:
            return {"success": False, "message": "Child not found"}
    
    def podar_nino(self, identificacion: int) -> dict:
        """Removes a child from the tree."""
        if self.leer_nino(identificacion) is None:
            return {"success": False, "message": "Child not found"}
        self.raiz = self._eliminar(self.raiz, identificacion)
        return {"success": True, "message": "Child deleted successfully"}
    
    def _eliminar(self, nodo: Optional[NodoNino], identificacion: int) -> Optional[NodoNino]:
        """Deletes a node from the tree recursively."""
        if nodo is None:
            return nodo
        
        if identificacion < nodo.identificacion:
            nodo.izquierdo = self._eliminar(nodo.izquierdo, identificacion)
        elif identificacion > nodo.identificacion:
            nodo.derecho = self._eliminar(nodo.derecho, identificacion)
        else:
            # Case 1: Node with no children or one child
            if nodo.izquierdo is None:
                return nodo.derecho
            elif nodo.derecho is None:
                return nodo.izquierdo
            
            # Case 2: Node with two children
            sucesor = self._minimo(nodo.derecho)
            nodo.identificacion = sucesor.identificacion
            nodo.nombre = sucesor.nombre
            nodo.genero = sucesor.genero
            nodo.derecho = self._eliminar(nodo.derecho, sucesor.identificacion)
        
        return nodo
    
    def _minimo(self, nodo: NodoNino) -> NodoNino:
        """Finds the node with the minimum value."""
        actual = nodo
        while actual.izquierdo:
            actual = actual.izquierdo
        return actual
    
    def listar_inorden(self) -> list[dict]:
        """Returns all children in ascending order by ID."""
        resultado = []
        self._inorden(self.raiz, resultado)
        return resultado
    
    def _inorden(self, nodo: Optional[NodoNino], resultado: list):
        """In-order tree traversal."""
        if nodo:
            self._inorden(nodo.izquierdo, resultado)
            resultado.append(nodo.to_dict())
            self._inorden(nodo.derecho, resultado)
    
    def listar_preorden(self) -> list[dict]:
        """Returns all children in pre-order."""
        resultado = []
        self._preorden(self.raiz, resultado)
        return resultado
    
    def _preorden(self, nodo: Optional[NodoNino], resultado: list):
        """Pre-order tree traversal."""
        if nodo:
            resultado.append(nodo.to_dict())
            self._preorden(nodo.izquierdo, resultado)
            self._preorden(nodo.derecho, resultado)
    
    def listar_postorden(self) -> list[dict]:
        """Returns all children in post-order."""
        resultado = []
        self._postorden(self.raiz, resultado)
        return resultado
    
    def _postorden(self, nodo: Optional[NodoNino], resultado: list):
        """Post-order tree traversal."""
        if nodo:
            self._postorden(nodo.izquierdo, resultado)
            self._postorden(nodo.derecho, resultado)
            resultado.append(nodo.to_dict())
