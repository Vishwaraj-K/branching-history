# Branching History Engine (CLI)
# Each input creates a node in a tree structure.
# Users can move forward, go back, and explore alternate paths.


class Node:
    """
    Represents a node in the branching history tree.
    Each node stores a value, a reference to its parent,
    and a list of child nodes (branches).
    """
    id_counter = 0

    def __init__(self, value, parent=None):
        self.id = Node.id_counter
        Node.id_counter += 1

        self.value = value
        self.parent = parent
        self.children = []


# Global registry for all nodes (id -> node)
# Enables direct access without full tree traversal
nodes = {}


# --- Initialize root node ---
value = input("Enter starting point: ")
root = Node(value)

print(root.id, root.value)

nodes[root.id] = root

# Pointer to track current position in the tree
current_node = root


# --- Main interaction loop ---
while True:

    # Display current state
    print("\nCurrent node:", current_node.id, current_node.value)

    if current_node.children:
        print("Choices from here:")
        for i, child in enumerate(current_node.children):
            print(f"  {i}: {child.value}")
    else:
        print("No choices yet.")

    choice = input(
        "Enter 'a' to add, 'b' to go back, 'f' to go forward, 'p' to show path, 'q' to quit: "
    )

    # --- Add new node (continue or branch) ---
    if choice == 'a':

        value = input("What happens next?\t")

        new_node = Node(value, parent=current_node)

        nodes[new_node.id] = new_node
        current_node.children.append(new_node)

        current_node = new_node

        print("Moved to:", current_node.id, current_node.value)

    # --- Move back to parent ---
    if choice == 'b':
        if current_node.parent is not None:
            current_node = current_node.parent
            print("Moved back to:", current_node.id, current_node.value)
        else:
            print("Already at starting point. Can't go back.")

    # --- Move forward to an existing child ---
    if choice == 'f':
        for i, child in enumerate(current_node.children):
            print(f"  {i}: {child.value}")

        index = int(input("Enter choice number: "))

        if 0 <= index < len(current_node.children):
            current_node = current_node.children[index]
            print("Moved to:", current_node.id, current_node.value)
        else:
            print("Invalid choice")

    # --- Show path from root to current node ---
    if choice == 'p':
        path = []
        node = current_node

        # Build path by traversing parent links
        while node is not None:
            path.append(node.value)
            node = node.parent

        path.reverse()

        print("Story so far:", " → ".join(path))

    # --- Exit program ---
    if choice == 'q':
        break