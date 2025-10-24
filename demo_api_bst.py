"""
Script for demonstrating the Binary Search Tree REST API.
Make sure the server is running before executing this script:
    uvicorn order_api.main:app --reload --app-dir src
"""
import requests
import json

BASE_URL = "http://localhost:8000/api/v1/children"


def print_section(title):
    """Prints a section title."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)


def print_response(response):
    """Prints the API response."""
    print(f"Status: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except:
        print(f"Response: {response.text}")


def main():
    print("\n" + "=" * 60)
    print("  REST API DEMONSTRATION - BINARY SEARCH TREE")
    print("=" * 60)
    
    # 1. List initial children (in-order)
    print_section("1. LIST INITIAL CHILDREN (In-Order)")
    response = requests.get(f"{BASE_URL}/?traversal=inorder")
    print_response(response)
    
    # 2. Get a specific child
    print_section("2. GET CHILD (ID: 1)")
    response = requests.get(f"{BASE_URL}/1")
    print_response(response)
    
    # 3. Create a new child
    print_section("3. CREATE NEW CHILD")
    new_child = {
        "identification": 110,
        "name": "Roberto",
        "gender": "M",
        "city": "Cali"
    }
    print(f"Data: {json.dumps(new_child, indent=2, ensure_ascii=False)}")
    response = requests.post(f"{BASE_URL}/", json=new_child)
    print_response(response)
    
    # 4. List children after insertion
    print_section("4. LIST CHILDREN AFTER INSERTION (Pre-Order)")
    response = requests.get(f"{BASE_URL}/?traversal=preorder")
    print_response(response)
    
    # 5. Update a child
    print_section("5. UPDATE CHILD (ID: 110)")
    update_data = {
        "name": "Roberto Carlos",
        "city": "Bogota"
    }
    print(f"Data: {json.dumps(update_data, indent=2, ensure_ascii=False)}")
    response = requests.put(f"{BASE_URL}/110", json=update_data)
    print_response(response)
    
    # 6. Verify update
    print_section("6. VERIFY UPDATE (ID: 110)")
    response = requests.get(f"{BASE_URL}/110")
    print_response(response)
    
    # 7. List in post-order
    print_section("7. LIST CHILDREN (Post-Order)")
    response = requests.get(f"{BASE_URL}/?traversal=postorder")
    print_response(response)
    
    # 8. Delete a child
    print_section("8. DELETE CHILD (ID: 110)")
    response = requests.delete(f"{BASE_URL}/110")
    print_response(response)
    
    # 9. Verify deletion
    print_section("9. VERIFY DELETION (ID: 110)")
    response = requests.get(f"{BASE_URL}/110")
    print_response(response)
    
    # 10. Reset tree
    print_section("10. RESET TREE")
    response = requests.post(f"{BASE_URL}/reset")
    print_response(response)
    
    # 11. List children after reset
    print_section("11. LIST CHILDREN AFTER RESET")
    response = requests.get(f"{BASE_URL}/?traversal=inorder")
    print_response(response)
    
    # 12. Get report by city and gender
    print_section("12. GET REPORT BY CITY AND GENDER")
    # First, add some children to different cities
    children_to_add = [
        {"identification": 10, "name": "Ana", "gender": "F", "city": "Bogota"},
        {"identification": 20, "name": "Luis", "gender": "M", "city": "Bogota"},
        {"identification": 30, "name": "Sofia", "gender": "F", "city": "Medellin"},
        {"identification": 40, "name": "Carlos", "gender": "M", "city": "Medellin"},
        {"identification": 50, "name": "Laura", "gender": "F", "city": "Cali"},
    ]
    for child in children_to_add:
        requests.post(f"{BASE_URL}/", json=child)
    
    response = requests.get(f"{BASE_URL}/KidsbyCityandGender")
    print_response(response)
    
    print("\n" + "=" * 60)
    print("  DEMONSTRATION COMPLETED")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
