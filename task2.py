class TreeNode:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

# --- Головна функція для Завдання 2 ---
def find_min_value(root):
    """
    Знаходить найменше значення у двійковому дереві пошуку.
    """
    # 1. Перевірка, чи дерево не порожнє
    if root is None:
        return None

    # 2. Починаємо з кореня
    current = root

    # 3. Рухаємося ліворуч, доки є лівий нащадок
    while current.left is not None:
        current = current.left

    # 4. Повертаємо значення знайденого вузла
    return current.val

# --- Тест ---
def insert(root, key):
    """Допоміжна функція для наповнення дерева"""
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
    #    /  \     \
    #   5   15     40
    
    root = TreeNode(20)
    insert(root, 10)
    insert(root, 30)
    insert(root, 40)
    insert(root, 15)
    insert(root, 5)  # <-- Найменший елемент

    min_val = find_min_value(root)
    print(f"Найменше значення в дереві: {min_val}") # Очікується 5