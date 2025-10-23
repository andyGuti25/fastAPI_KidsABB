"""
API endpoints for managing children with BST.
"""
from fastapi import APIRouter, HTTPException, Path, Query
from order_api.schemas.nino_schema import (
    NinoCreate,
    NinoUpdate,
    NinoResponse,
    MessageResponse,
    NinoListResponse
)
from order_api.service.nino_service import NinoService

router = APIRouter(prefix="/ninos", tags=["Children BST"])

# Service instance (Singleton)
nino_service = NinoService()


@router.post(
    "/",
    response_model=MessageResponse,
    status_code=201,
    summary="Create a child",
    description="Creates a new child in the binary search tree"
)
async def crear_nino(nino: NinoCreate):
    """Creates a new child in the BST."""
    resultado = nino_service.crear_nino(
        nino.identificacion,
        nino.nombre,
        nino.genero
    )
    
    if not resultado["success"]:
        raise HTTPException(status_code=400, detail=resultado["message"])
    
    return resultado


@router.get(
    "/{identificacion}",
    response_model=NinoResponse,
    summary="Get a child",
    description="Searches for a child by their ID"
)
async def obtener_nino(
    identificacion: int = Path(..., gt=0, description="Identificacion del nino")
):
    """Gets a child by their ID."""
    nino = nino_service.obtener_nino(identificacion)
    
    if nino is None:
        raise HTTPException(status_code=404, detail="Child not found")
    
    return nino


@router.put(
    "/{identificacion}",
    response_model=MessageResponse,
    summary="Update a child",
    description="Updates an existing child's information"
)
async def actualizar_nino(
    nino_update: NinoUpdate,
    identificacion: int = Path(..., gt=0, description="Identificacion del nino")
):
    """Updates a child's information."""
    if nino_update.nombre is None and nino_update.genero is None:
        raise HTTPException(
            status_code=400,
            detail="At least one field to update must be provided"
        )
    
    resultado = nino_service.actualizar_nino(
        identificacion,
        nino_update.nombre,
        nino_update.genero
    )
    
    if not resultado["success"]:
        raise HTTPException(status_code=404, detail=resultado["message"])
    
    return resultado


@router.delete(
    "/{identificacion}",
    response_model=MessageResponse,
    summary="Delete a child",
    description="Removes a child from the tree (prune)"
)
async def eliminar_nino(
    identificacion: int = Path(..., gt=0, description="Identificacion del nino")
):
    """Deletes a child from the BST."""
    resultado = nino_service.eliminar_nino(identificacion)
    
    if not resultado["success"]:
        raise HTTPException(status_code=404, detail=resultado["message"])
    
    return resultado


@router.get(
    "/",
    response_model=NinoListResponse,
    summary="List children",
    description="Lists all children based on the specified traversal type"
)
async def listar_ninos(
    recorrido: str = Query(
        "inorden",
        description="Tree traversal type",
        pattern="^(inorden|preorden|postorden)$"
    )
):
    """Lists all children based on the traversal type."""
    if recorrido == "inorden":
        children = nino_service.listar_ninos_inorden()
    elif recorrido == "preorden":
        children = nino_service.listar_ninos_preorden()
    elif recorrido == "postorden":
        children = nino_service.listar_ninos_postorden()
    else:
        raise HTTPException(
            status_code=400,
            detail="Invalid traversal. Use: inorden, preorden or postorden"
        )
    
    return {
        "total": len(children),
        "recorrido": recorrido,
        "ninos": children
    }


@router.post(
    "/reiniciar",
    response_model=MessageResponse,
    summary="Reset tree",
    description="Resets the tree with sample data"
)
async def reiniciar_arbel():
    """Resets the tree with sample data."""
    return nino_service.reiniciar_arbol()
