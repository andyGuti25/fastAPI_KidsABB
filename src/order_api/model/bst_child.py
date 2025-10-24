"""
Binary Search Tree model for managing children.
"""
from typing import Optional


class Child:
    """Child data model."""
    
    def __init__(self, identification: int, name: str, gender: str, city: str):
        self.identification = identification
        self.name = name
        self.gender = gender
        self.city = city
    
    def to_dict(self) -> dict:
        """Converts the child to a dictionary."""
        return {
            "identification": self.identification,
            "name": self.name,
            "gender": self.gender,
            "city": self.city
        }


class Node:
    """Binary tree node containing child data."""
    
    def __init__(self, child: Child):
        self.data = child
        self.left: Optional['Node'] = None
        self.right: Optional['Node'] = None
    
    def to_dict(self) -> dict:
        """Converts the node data to a dictionary."""
        return self.data.to_dict()


class BinarySearchTreeChildren:
    """Binary Search Tree for managing children."""
    
    def __init__(self):
        self.root: Optional[Node] = None
    
    def create_child(self, identification: int, name: str, gender: str, city: str) -> dict:
        """Creates a new child in the tree."""
        child = Child(identification, name, gender, city)
        new_node = Node(child)
        if self.root is None:
            self.root = new_node
            return {"success": True, "message": "Child created successfully"}
        else:
            return self._insert(self.root, new_node)
    
    def _insert(self, node: Node, new_node: Node) -> dict:
        """Inserts a node into the tree recursively."""
        if new_node.data.identification < node.data.identification:
            if node.left is None:
                node.left = new_node
                return {"success": True, "message": "Child created successfully"}
            else:
                return self._insert(node.left, new_node)
        elif new_node.data.identification > node.data.identification:
            if node.right is None:
                node.right = new_node
                return {"success": True, "message": "Child created successfully"}
            else:
                return self._insert(node.right, new_node)
        else:
            return {"success": False, "message": "ID already exists"}
    
    def get_child(self, identification: int) -> Optional[Node]:
        """Searches for a child by their ID."""
        return self._search(self.root, identification)
    
    def _search(self, node: Optional[Node], identification: int) -> Optional[Node]:
        """Searches for a node recursively."""
        if node is None:
            return None
        if identification == node.data.identification:
            return node
        elif identification < node.data.identification:
            return self._search(node.left, identification)
        else:
            return self._search(node.right, identification)
    
    def update_child(
        self, 
        identification: int, 
        new_name: Optional[str] = None, 
        new_gender: Optional[str] = None,
        new_city: Optional[str] = None
    ) -> dict:
        """Updates a child's information."""
        node = self.get_child(identification)
        if node:
            if new_name:
                node.data.name = new_name
            if new_gender:
                node.data.gender = new_gender
            if new_city:
                node.data.city = new_city
            return {"success": True, "message": "Child updated successfully"}
        else:
            return {"success": False, "message": "Child not found"}
    
    def delete_child(self, identification: int) -> dict:
        """Removes a child from the tree."""
        if self.get_child(identification) is None:
            return {"success": False, "message": "Child not found"}
        self.root = self._delete(self.root, identification)
        return {"success": True, "message": "Child deleted successfully"}
    
    def _delete(self, node: Optional[Node], identification: int) -> Optional[Node]:
        """Deletes a node from the tree recursively."""
        if node is None:
            return node
        
        if identification < node.data.identification:
            node.left = self._delete(node.left, identification)
        elif identification > node.data.identification:
            node.right = self._delete(node.right, identification)
        else:
            # Case 1: Node with no children or one child
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            
            # Case 2: Node with two children
            successor = self._minimum(node.right)
            node.data.identification = successor.data.identification
            node.data.name = successor.data.name
            node.data.gender = successor.data.gender
            node.data.city = successor.data.city
            node.right = self._delete(node.right, successor.data.identification)
        
        return node
    
    def _minimum(self, node: Node) -> Node:
        """Finds the node with the minimum value."""
        current = node
        while current.left:
            current = current.left
        return current
    
    def list_inorder(self) -> list[dict]:
        """Returns all children in ascending order by ID."""
        result = []
        self._inorder(self.root, result)
        return result
    
    def _inorder(self, node: Optional[Node], result: list):
        """In-order tree traversal."""
        if node:
            self._inorder(node.left, result)
            result.append(node.to_dict())
            self._inorder(node.right, result)
    
    def list_preorder(self) -> list[dict]:
        """Returns all children in pre-order."""
        result = []
        self._preorder(self.root, result)
        return result
    
    def _preorder(self, node: Optional[Node], result: list):
        """Pre-order tree traversal."""
        if node:
            result.append(node.to_dict())
            self._preorder(node.left, result)
            self._preorder(node.right, result)
    
    def list_postorder(self) -> list[dict]:
        """Returns all children in post-order."""
        result = []
        self._postorder(self.root, result)
        return result
    
    def _postorder(self, node: Optional[Node], result: list):
        """Post-order tree traversal."""
        if node:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.to_dict())
    
    def get_report_by_city_and_gender(self) -> list[dict]:
        """Returns a report of children grouped by city and gender."""
        children = self.list_inorder()
        
        # Group by city
        city_data = {}
        for child in children:
            city = child["city"]
            gender = child["gender"]
            
            if city not in city_data:
                city_data[city] = {"M": 0, "F": 0}
            
            city_data[city][gender] += 1
        
        # Format the report
        report = []
        for city, genders in sorted(city_data.items()):
            report.append({
                "city": city,
                "gender": {
                    "male": genders["M"],
                    "female": genders["F"]
                },
                "total": genders["M"] + genders["F"]
            })
        
        return report
