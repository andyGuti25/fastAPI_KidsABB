"""
API endpoints for managing children with BST.
"""
from fastapi import APIRouter, HTTPException, Path, Query
from order_api.schemas.child_schema import (
    ChildCreate,
    ChildUpdate,
    ChildResponse,
    MessageResponse,
    ChildListResponse,
    CityGenderReport
)
from order_api.service.child_service import ChildService

router = APIRouter(prefix="/children", tags=["Children BST"])

# Service instance (Singleton)
child_service = ChildService()


@router.post(
    "/",
    response_model=MessageResponse,
    status_code=201,
    summary="Create a child",
    description="Creates a new child in the binary search tree"
)
async def create_child(child: ChildCreate):
    """Creates a new child in the BST."""
    result = child_service.create_child(
        child.identification,
        child.name,
        child.gender,
        child.city
    )
    
    if not result["success"]:
        raise HTTPException(status_code=400, detail=result["message"])
    
    return result


@router.get(
    "/KidsbyCityandGender",
    response_model=list[CityGenderReport],
    summary="Get report by city and gender",
    description="Returns a report of children grouped by city and gender"
)
async def kids_by_city_and_gender():
    """Gets a report of children grouped by city and gender."""
    return child_service.get_report_by_city_and_gender()


@router.get(
    "/{identification}",
    response_model=ChildResponse,
    summary="Get a child",
    description="Searches for a child by their ID"
)
async def get_child(
    identification: int = Path(..., gt=0, description="Child's identification")
):
    """Gets a child by their ID."""
    child = child_service.get_child(identification)
    
    if child is None:
        raise HTTPException(status_code=404, detail="Child not found")
    
    return child


@router.put(
    "/{identification}",
    response_model=MessageResponse,
    summary="Update a child",
    description="Updates an existing child's information"
)
async def update_child(
    child_update: ChildUpdate,
    identification: int = Path(..., gt=0, description="Child's identification")
):
    """Updates a child's information."""
    if child_update.name is None and child_update.gender is None and child_update.city is None:
        raise HTTPException(
            status_code=400,
            detail="At least one field to update must be provided"
        )
    
    result = child_service.update_child(
        identification,
        child_update.name,
        child_update.gender,
        child_update.city
    )
    
    if not result["success"]:
        raise HTTPException(status_code=404, detail=result["message"])
    
    return result


@router.delete(
    "/{identification}",
    response_model=MessageResponse,
    summary="Delete a child",
    description="Removes a child from the tree (prune)"
)
async def delete_child(
    identification: int = Path(..., gt=0, description="Child's identification")
):
    """Deletes a child from the BST."""
    result = child_service.delete_child(identification)
    
    if not result["success"]:
        raise HTTPException(status_code=404, detail=result["message"])
    
    return result


@router.get(
    "/",
    response_model=ChildListResponse,
    summary="List children",
    description="Lists all children based on the specified traversal type"
)
async def list_children(
    traversal: str = Query(
        "inorder",
        description="Tree traversal type",
        pattern="^(inorder|preorder|postorder)$"
    )
):
    """Lists all children based on the traversal type."""
    if traversal == "inorder":
        children = child_service.list_children_inorder()
    elif traversal == "preorder":
        children = child_service.list_children_preorder()
    elif traversal == "postorder":
        children = child_service.list_children_postorder()
    else:
        raise HTTPException(
            status_code=400,
            detail="Invalid traversal. Use: inorder, preorder or postorder"
        )
    
    return {
        "total": len(children),
        "traversal": traversal,
        "children": children
    }


@router.post(
    "/reset",
    response_model=MessageResponse,
    summary="Reset tree",
    description="Resets the tree with sample data"
)
async def reset_tree():
    """Resets the tree with sample data."""
    return child_service.reset_tree()
