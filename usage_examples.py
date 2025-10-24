"""
Usage examples for the Binary Search Tree of Children.
This file demonstrates how to use the BST directly (without the API).
"""
from order_api.model.bst_child import BinarySearchTreeChildren, Child, Node


def print_section(title):
    """Prints a section title."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)


def main():
    print("\n" + "=" * 60)
    print("  BINARY SEARCH TREE USAGE EXAMPLES")
    print("=" * 60)
    
    # Create a new tree
    print_section("1. CREATE EMPTY TREE")
    tree = BinarySearchTreeChildren()
    print("Empty tree created")
    print(f"Root: {tree.root}")
    
    # Insert children
    print_section("2. INSERT CHILDREN")
    children_data = [
        (105, "Maria", "F", "Bogota"),
        (103, "Carlos", "M", "Cali"),
        (107, "Ana", "F", "Medellin"),
        (101, "Pedro", "M", "Cartagena"),
        (104, "Lucia", "F", "Barranquilla"),
        (106, "Juan", "M", "Manizales"),
        (108, "Sofia", "F", "Pereira")
    ]
    
    for child_id, name, gender, city in children_data:
        result = tree.create_child(child_id, name, gender, city)
        print(f"Created: ID={child_id}, Name={name}, Gender={gender}, City={city} -> {result['message']}")
    
    # List in-order
    print_section("3. LIST CHILDREN (In-Order)")
    children = tree.list_inorder()
    print("Children in ascending order by ID:")
    for child in children:
        print(f"  ID: {child['identification']}, Name: {child['name']}, Gender: {child['gender']}, City: {child['city']}")
    
    # List pre-order
    print_section("4. LIST CHILDREN (Pre-Order)")
    children = tree.list_preorder()
    print("Children in pre-order:")
    for child in children:
        print(f"  ID: {child['identification']}, Name: {child['name']}")
    
    # List post-order
    print_section("5. LIST CHILDREN (Post-Order)")
    children = tree.list_postorder()
    print("Children in post-order:")
    for child in children:
        print(f"  ID: {child['identification']}, Name: {child['name']}")
    
    # Get specific child
    print_section("6. GET SPECIFIC CHILD (ID: 103)")
    node = tree.get_child(103)
    if node:
        print(f"Found: {node.to_dict()}")
    else:
        print("Child not found")
    
    # Update a child
    print_section("7. UPDATE CHILD (ID: 103)")
    result = tree.update_child(103, new_name="Carlos Alberto", new_city="Armenia")
    print(f"Update result: {result['message']}")
    node = tree.get_child(103)
    if node:
        print(f"Updated data: {node.to_dict()}")
    
    # Delete a child
    print_section("8. DELETE CHILD (ID: 101)")
    result = tree.delete_child(101)
    print(f"Delete result: {result['message']}")
    print(f"Children after deletion:")
    children = tree.list_inorder()
    for child in children:
        print(f"  ID: {child['identification']}, Name: {child['name']}")
    
    # Try to get deleted child
    print_section("9. TRY TO GET DELETED CHILD (ID: 101)")
    node = tree.get_child(101)
    if node:
        print(f"Found: {node.to_dict()}")
    else:
        print("Child not found (successfully deleted)")
    
    # Tree structure
    print_section("10. TREE STRUCTURE")
    print("Tree structure (Root -> Left/Right):")
    print(f"Root: {tree.root.data.identification} ({tree.root.data.name})")
    if tree.root.left:
        print(f"  Left: {tree.root.left.data.identification} ({tree.root.left.data.name})")
        if tree.root.left.left:
            print(f"    Left: {tree.root.left.left.data.identification} ({tree.root.left.left.data.name})" if tree.root.left.left else "    Left: None")
        if tree.root.left.right:
            print(f"    Right: {tree.root.left.right.data.identification} ({tree.root.left.right.data.name})")
    if tree.root.right:
        print(f"  Right: {tree.root.right.data.identification} ({tree.root.right.data.name})")
        if tree.root.right.left:
            print(f"    Left: {tree.root.right.left.data.identification} ({tree.root.right.left.data.name})")
        if tree.root.right.right:
            print(f"    Right: {tree.root.right.right.data.identification} ({tree.root.right.right.data.name})")
    
    print("\n" + "=" * 60)
    print("  EXAMPLES COMPLETED")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
