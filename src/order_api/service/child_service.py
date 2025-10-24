"""
Service for managing the business logic of the children's BST.
"""
from typing import Optional
from order_api.model.bst_child import BinarySearchTreeChildren, Node


class ChildService:
    """Singleton service for managing the children's tree."""
    
    _instance: Optional['ChildService'] = None
    _tree: Optional[BinarySearchTreeChildren] = None
    
    def __new__(cls):
        """Singleton pattern implementation."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._tree = BinarySearchTreeChildren()
            cls._instance._initialize_sample_data()
        return cls._instance
    
    def _initialize_sample_data(self):
        """Initializes the tree with sample data."""
        sample_data = [
            (1, "Andres", "M", "Bogota"),
        ]
        for child_id, name, gender, city in sample_data:
            self._tree.create_child(child_id, name, gender, city)
    
    def create_child(self, identification: int, name: str, gender: str, city: str) -> dict:
        """Creates a new child in the tree."""
        return self._tree.create_child(identification, name, gender, city)
    
    def get_child(self, identification: int) -> Optional[dict]:
        """Gets a child by their ID."""
        node = self._tree.get_child(identification)
        if node:
            return node.to_dict()
        return None
    
    def update_child(
        self, 
        identification: int, 
        name: Optional[str] = None, 
        gender: Optional[str] = None,
        city: Optional[str] = None
    ) -> dict:
        """Updates a child's information."""
        return self._tree.update_child(identification, name, gender, city)
    
    def delete_child(self, identification: int) -> dict:
        """Deletes a child from the tree."""
        return self._tree.delete_child(identification)
    
    def list_children_inorder(self) -> list[dict]:
        """Lists all children in ascending order by ID."""
        return self._tree.list_inorder()
    
    def list_children_preorder(self) -> list[dict]:
        """Lists all children in pre-order."""
        return self._tree.list_preorder()
    
    def list_children_postorder(self) -> list[dict]:
        """Lists all children in post-order."""
        return self._tree.list_postorder()
    
    def reset_tree(self) -> dict:
        """Resets the tree with sample data."""
        self._tree = BinarySearchTreeChildren()
        self._initialize_sample_data()
        return {"success": True, "message": "Tree reset with sample data"}
    
    def get_report_by_city_and_gender(self) -> list[dict]:
        """Gets a report of children grouped by city and gender."""
        return self._tree.get_report_by_city_and_gender()
