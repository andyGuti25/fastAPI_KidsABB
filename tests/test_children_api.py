"""
Tests for the Children API with BST.
"""
import pytest
from fastapi.testclient import TestClient
from order_api.main import app

client = TestClient(app)


class TestChildrenAPI:
    """Tests for children endpoints."""
    
    def setup_method(self):
        """Resets the tree before each test."""
        client.post("/api/v1/children/reset")
    
    def test_list_children_inorder(self):
        """Test to list children in order."""
        response = client.get("/api/v1/children/?traversal=inorder")
        assert response.status_code == 200
        data = response.json()
        assert data["traversal"] == "inorder"
        assert data["total"] == 1
        assert len(data["children"]) == 1
        # Verify they are sorted by ID
        ids = [child["identification"] for child in data["children"]]
        assert ids == sorted(ids)
    
    def test_list_children_preorder(self):
        """Test to list children in pre-order."""
        response = client.get("/api/v1/children/?traversal=preorder")
        assert response.status_code == 200
        data = response.json()
        assert data["traversal"] == "preorder"
        assert data["total"] == 1
    
    def test_list_children_postorder(self):
        """Test to list children in post-order."""
        response = client.get("/api/v1/children/?traversal=postorder")
        assert response.status_code == 200
        data = response.json()
        assert data["traversal"] == "postorder"
        assert data["total"] == 1
    
    def test_get_existing_child(self):
        """Test to get an existing child."""
        response = client.get("/api/v1/children/1")
        assert response.status_code == 200
        data = response.json()
        assert data["identification"] == 1
        assert data["name"] == "Andres"
        assert data["gender"] == "M"
    
    def test_get_non_existing_child(self):
        """Test to get a child that doesn't exist."""
        response = client.get("/api/v1/children/999")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()
    
    def test_create_child_successfully(self):
        """Test to create a child successfully."""
        new_child = {
            "identification": 110,
            "name": "Roberto",
            "gender": "M",
            "city": "Cali"
        }
        response = client.post("/api/v1/children/", json=new_child)
        assert response.status_code == 201
        data = response.json()
        assert data["success"] is True
        
        # Verify it was created
        response = client.get("/api/v1/children/110")
        assert response.status_code == 200
        assert response.json()["name"] == "Roberto"
    
    def test_create_duplicate_child(self):
        """Test to create a child with duplicate ID."""
        new_child = {
            "identification": 1,  # Already exists
            "name": "Other",
            "gender": "M",
            "city": "Bogota"
        }
        response = client.post("/api/v1/children/", json=new_child)
        assert response.status_code == 400
        assert "already exists" in response.json()["detail"].lower()
    
    def test_create_child_invalid_gender(self):
        """Test to create a child with invalid gender."""
        new_child = {
            "identification": 120,
            "name": "Test",
            "gender": "X",  # Invalid
            "city": "Bogota"
        }
        response = client.post("/api/v1/children/", json=new_child)
        assert response.status_code == 422
    
    def test_update_child_name(self):
        """Test to update a child's name."""
        update_data = {
            "name": "Andres Felipe"
        }
        response = client.put("/api/v1/children/1", json=update_data)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        
        # Verify update
        response = client.get("/api/v1/children/1")
        assert response.json()["name"] == "Andres Felipe"
    
    def test_update_child_gender(self):
        """Test to update a child's gender."""
        update_data = {
            "gender": "F"
        }
        response = client.put("/api/v1/children/1", json=update_data)
        assert response.status_code == 200
        
        # Verify update
        response = client.get("/api/v1/children/1")
        assert response.json()["gender"] == "F"
    
    def test_update_child_complete(self):
        """Test to update name, gender and city."""
        update_data = {
            "name": "Andres Jose",
            "gender": "M",
            "city": "Medellin"
        }
        response = client.put("/api/v1/children/1", json=update_data)
        assert response.status_code == 200
        
        # Verify update
        response = client.get("/api/v1/children/1")
        data = response.json()
        assert data["name"] == "Andres Jose"
        assert data["gender"] == "M"
        assert data["city"] == "Medellin"
    
    def test_update_non_existing_child(self):
        """Test to update a child that doesn't exist."""
        update_data = {
            "name": "Test"
        }
        response = client.put("/api/v1/children/999", json=update_data)
        assert response.status_code == 404
    
    def test_update_without_data(self):
        """Test to update without providing data."""
        update_data = {}
        response = client.put("/api/v1/children/1", json=update_data)
        assert response.status_code == 400
    
    def test_delete_existing_child(self):
        """Test to delete an existing child."""
        # First create a child to delete
        new_child = {
            "identification": 200,
            "name": "ToDelete",
            "gender": "M",
            "city": "Cali"
        }
        client.post("/api/v1/children/", json=new_child)
        
        response = client.delete("/api/v1/children/200")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        
        # Verify it was deleted
        response = client.get("/api/v1/children/200")
        assert response.status_code == 404
    
    def test_delete_non_existing_child(self):
        """Test to delete a child that doesn't exist."""
        response = client.delete("/api/v1/children/999")
        assert response.status_code == 404
    
    def test_reset_tree(self):
        """Test to reset the tree."""
        # Create some children
        client.post("/api/v1/children/", json={
            "identification": 10,
            "name": "Test1",
            "gender": "M",
            "city": "Bogota"
        })
        client.post("/api/v1/children/", json={
            "identification": 20,
            "name": "Test2",
            "gender": "F",
            "city": "Cali"
        })
        
        # Reset
        response = client.post("/api/v1/children/reset")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        
        # Verify the tree was reset
        response = client.get("/api/v1/children/?traversal=inorder")
        assert response.json()["total"] == 1
    
    def test_complete_crud_flow(self):
        """Test of the complete CRUD flow."""
        # 1. Create
        new_child = {
            "identification": 150,
            "name": "TestChild",
            "gender": "M",
            "city": "Cartagena"
        }
        response = client.post("/api/v1/children/", json=new_child)
        assert response.status_code == 201
        
        # 2. Read
        response = client.get("/api/v1/children/150")
        assert response.status_code == 200
        assert response.json()["name"] == "TestChild"
        
        # 3. Update
        update_data = {"name": "UpdatedTestChild"}
        response = client.put("/api/v1/children/150", json=update_data)
        assert response.status_code == 200
        
        response = client.get("/api/v1/children/150")
        assert response.json()["name"] == "UpdatedTestChild"
        
        # 4. Delete
        response = client.delete("/api/v1/children/150")
        assert response.status_code == 200
        
        response = client.get("/api/v1/children/150")
        assert response.status_code == 404
