"""
Unit tests for the BST model.
"""
import pytest
from order_api.model.bst_child import BinarySearchTreeChildren, Node, Child


class TestChild:
    """Tests for the Child class."""
    
    def test_create_child(self):
        """Test to create a child."""
        child = Child(105, "Maria", "F", "Bogota")
        assert child.identification == 105
        assert child.name == "Maria"
        assert child.gender == "F"
        assert child.city == "Bogota"
    
    def test_child_to_dict(self):
        """Test to convert child to dictionary."""
        child = Child(105, "Maria", "F", "Bogota")
        data = child.to_dict()
        assert data == {
            "identification": 105,
            "name": "Maria",
            "gender": "F",
            "city": "Bogota"
        }


class TestNode:
    """Tests for the Node class."""
    
    def test_create_node(self):
        """Test to create a node."""
        child = Child(105, "Maria", "F", "Bogota")
        node = Node(child)
        assert node.data == child
        assert node.left is None
        assert node.right is None
    
    def test_node_to_dict(self):
        """Test to convert node to dictionary."""
        child = Child(105, "Maria", "F", "Bogota")
        node = Node(child)
        data = node.to_dict()
        assert data == {
            "identification": 105,
            "name": "Maria",
            "gender": "F",
            "city": "Bogota"
        }


class TestBinarySearchTreeChildren:
    """Tests for the BinarySearchTreeChildren class."""
    
    def test_create_empty_tree(self):
        """Test to create an empty tree."""
        tree = BinarySearchTreeChildren()
        assert tree.root is None
    
    def test_create_child_in_empty_tree(self):
        """Test to create a child in empty tree."""
        tree = BinarySearchTreeChildren()
        result = tree.create_child(105, "Maria", "F", "Bogota")
        assert result["success"] is True
        assert tree.root is not None
        assert tree.root.data.identification == 105
    
    def test_create_multiple_children(self):
        """Test to create multiple children."""
        tree = BinarySearchTreeChildren()
        tree.create_child(105, "Maria", "F", "Bogota")
        tree.create_child(103, "Carlos", "M", "Cali")
        tree.create_child(107, "Ana", "F", "Medellin")
        
        assert tree.root.data.identification == 105
        assert tree.root.left.data.identification == 103
        assert tree.root.right.data.identification == 107
    
    def test_create_duplicate_child(self):
        """Test to create a child with duplicate ID."""
        tree = BinarySearchTreeChildren()
        tree.create_child(105, "Maria", "F", "Bogota")
        result = tree.create_child(105, "Other", "M", "Cali")
        assert result["success"] is False
        assert "already exists" in result["message"].lower()
    
    def test_get_existing_child(self):
        """Test to get an existing child."""
        tree = BinarySearchTreeChildren()
        tree.create_child(105, "Maria", "F", "Bogota")
        tree.create_child(103, "Carlos", "M", "Cali")
        
        node = tree.get_child(103)
        assert node is not None
        assert node.data.identification == 103
        assert node.data.name == "Carlos"
    
    def test_get_non_existing_child(self):
        """Test to get a child that doesn't exist."""
        tree = BinarySearchTreeChildren()
        tree.create_child(105, "Maria", "F", "Bogota")
        
        node = tree.get_child(999)
        assert node is None
    
    def test_update_child_name(self):
        """Test to update a child's name."""
        tree = BinarySearchTreeChildren()
        tree.create_child(105, "Maria", "F", "Bogota")
        
        result = tree.update_child(105, new_name="Maria Jose")
        assert result["success"] is True
        
        node = tree.get_child(105)
        assert node.data.name == "Maria Jose"
        assert node.data.gender == "F"
    
    def test_update_child_gender(self):
        """Test to update a child's gender."""
        tree = BinarySearchTreeChildren()
        tree.create_child(105, "Maria", "F", "Bogota")
        
        result = tree.update_child(105, new_gender="M")
        assert result["success"] is True
        
        node = tree.get_child(105)
        assert node.data.gender == "M"
    
    def test_update_child_city(self):
        """Test to update a child's city."""
        tree = BinarySearchTreeChildren()
        tree.create_child(105, "Maria", "F", "Bogota")
        
        result = tree.update_child(105, new_city="Cali")
        assert result["success"] is True
        
        node = tree.get_child(105)
        assert node.data.city == "Cali"
    
    def test_update_non_existing_child(self):
        """Test to update a child that doesn't exist."""
        tree = BinarySearchTreeChildren()
        result = tree.update_child(999, new_name="Test")
        assert result["success"] is False
    
    def test_delete_child_no_children(self):
        """Test to delete a child with no children."""
        tree = BinarySearchTreeChildren()
        tree.create_child(105, "Maria", "F", "Bogota")
        tree.create_child(103, "Carlos", "M", "Cali")
        
        result = tree.delete_child(103)
        assert result["success"] is True
        assert tree.get_child(103) is None
    
    def test_delete_child_one_child(self):
        """Test to delete a child with one child."""
        tree = BinarySearchTreeChildren()
        tree.create_child(105, "Maria", "F", "Bogota")
        tree.create_child(103, "Carlos", "M", "Cali")
        tree.create_child(101, "Pedro", "M", "Cartagena")
        
        tree.delete_child(103)
        assert tree.get_child(103) is None
        assert tree.get_child(101) is not None
    
    def test_delete_child_two_children(self):
        """Test to delete a child with two children."""
        tree = BinarySearchTreeChildren()
        tree.create_child(105, "Maria", "F", "Bogota")
        tree.create_child(103, "Carlos", "M", "Cali")
        tree.create_child(107, "Ana", "F", "Medellin")
        tree.create_child(101, "Pedro", "M", "Cartagena")
        tree.create_child(104, "Lucia", "F", "Barranquilla")
        
        tree.delete_child(103)
        assert tree.get_child(103) is None
        assert tree.get_child(101) is not None
        assert tree.get_child(104) is not None
    
    def test_delete_non_existing_child(self):
        """Test to delete a child that doesn't exist."""
        tree = BinarySearchTreeChildren()
        result = tree.delete_child(999)
        assert result["success"] is False
    
    def test_list_inorder(self):
        """Test to list children in order."""
        tree = BinarySearchTreeChildren()
        tree.create_child(105, "Maria", "F", "Bogota")
        tree.create_child(103, "Carlos", "M", "Cali")
        tree.create_child(107, "Ana", "F", "Medellin")
        tree.create_child(101, "Pedro", "M", "Cartagena")
        
        children = tree.list_inorder()
        ids = [child["identification"] for child in children]
        assert ids == [101, 103, 105, 107]
    
    def test_list_preorder(self):
        """Test to list children in pre-order."""
        tree = BinarySearchTreeChildren()
        tree.create_child(105, "Maria", "F", "Bogota")
        tree.create_child(103, "Carlos", "M", "Cali")
        tree.create_child(107, "Ana", "F", "Medellin")
        
        children = tree.list_preorder()
        ids = [child["identification"] for child in children]
        assert ids == [105, 103, 107]
    
    def test_list_postorder(self):
        """Test to list children in post-order."""
        tree = BinarySearchTreeChildren()
        tree.create_child(105, "Maria", "F", "Bogota")
        tree.create_child(103, "Carlos", "M", "Cali")
        tree.create_child(107, "Ana", "F", "Medellin")
        
        children = tree.list_postorder()
        ids = [child["identification"] for child in children]
        assert ids == [103, 107, 105]
    
    def test_complete_tree_structure(self):
        """Test to verify the complete tree structure."""
        tree = BinarySearchTreeChildren()
        tree.create_child(105, "Maria", "F", "Bogota")
        tree.create_child(103, "Carlos", "M", "Cali")
        tree.create_child(107, "Ana", "F", "Medellin")
        tree.create_child(101, "Pedro", "M", "Cartagena")
        tree.create_child(104, "Lucia", "F", "Barranquilla")
        tree.create_child(106, "Juan", "M", "Manizales")
        tree.create_child(108, "Sofia", "F", "Pereira")
        
        # Verify structure
        assert tree.root.data.identification == 105
        assert tree.root.left.data.identification == 103
        assert tree.root.right.data.identification == 107
        assert tree.root.left.left.data.identification == 101
        assert tree.root.left.right.data.identification == 104
        assert tree.root.right.left.data.identification == 106
        assert tree.root.right.right.data.identification == 108
