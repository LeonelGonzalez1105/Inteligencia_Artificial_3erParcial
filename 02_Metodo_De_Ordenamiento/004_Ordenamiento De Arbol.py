# Primero, definimos la estructura del nodo del árbol
class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

# Función para insertar un nuevo nodo en el BST
def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if key < root.val:
            root.left = insert(root.left, key)
        else:
            root.right = insert(root.right, key)
    return root

# Función para hacer el recorrido in-order (que da los elementos en orden)
def inorder_traversal(root, res):
    if root:
        inorder_traversal(root.left, res)
        res.append(root.val)
        inorder_traversal(root.right, res)

def tree_sort(arr):
    if not arr:
        return []
    
    # Construye el BST
    root = Node(arr[0])
    for i in range(1, len(arr)):
        insert(root, arr[i])
        
    # Obtiene la lista ordenada con el recorrido in-order
    sorted_list = []
    inorder_traversal(root, sorted_list)
    return sorted_list

# --- Demostración ---
lista_demo = [64, 25, 12, 22, 11]
print(f"Árbol: {tree_sort(lista_demo.copy())}")