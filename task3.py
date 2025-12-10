class TreeNode:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

# --- Головна функція для Завдання 3 ---
def sum_tree_values(root):
    """
    Рекурсивно знаходить суму всіх значень у дереві.
    """
    # 1. Базовий випадок: якщо дерева немає, сума = 0
    if root is None:
        return 0

    # 2. Рекурсивний крок:
    # значення поточного + сума лівого + сума правого
    return root.val + sum_tree_values(root.left) + sum_tree_values(root.right)

# --- Тест ---
def insert(root, key):
    """Допоміжна функція для наповнення"""
    if root is None:
        return TreeNode(key)
    if key < root.val:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root

if __name__ == "__main__":
    # Створення дерева
    #        20
    #       /  \
    #     10    30
    #    /  \     
    #   5   15     
    
    root = TreeNode(20)
    insert(root, 10)
    insert(root, 30)
    insert(root, 5)
    insert(root, 15)

    # Розрахунок очікуваної суми: 20 + 10 + 30 + 5 + 15 = 80
    total_sum = sum_tree_values(root)
    print(f"Сума всіх значень у дереві: {total_sum}")