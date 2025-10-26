class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def serialize(root):
    if not root:
        return "None"
    return str(root.val) + "," + serialize(root.left) + "," + serialize(root.right)

def deserialize(data):
    nodes = data.split(",")
    def build():
        val = nodes.pop(0)
        if val == "None":
            return None
        node = TreeNode(int(val))
        node.left = build()
        node.right = build()
        return node
    return build()

# Example usage:
root = TreeNode(1, TreeNode(2), TreeNode(3))
serialized = serialize(root)
print("Serialized:", serialized)
deserialized = deserialize(serialized)

# Simple in-order traversal for checking deserialization
def inorder(node):
    if node:
        inorder(node.left)
        print(node.val, end=" ")
        inorder(node.right)

print("Deserialized (In-order):")
inorder(deserialized)
