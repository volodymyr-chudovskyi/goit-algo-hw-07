class TreeNode:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

def insert(root, key):
    """Допоміжна функція для вставки (щоб створити дерево для тесту)"""
    if root is None:
        return TreeNode(key)
    else:
        if key < root.val:
            root.left = insert(root.left, key)
        else:
            root.right = insert(root.right, key)
    return root

# --- Головна функція для Завдання 1 ---
def find_max_value(root):
    """
    Знаходить найбільше значення у двійковому дереві пошуку.
    """
    # 1. Перевірка, чи дерево не порожнє
    if root is None:
        return None

    # 2. Починаємо з кореня
    current = root

    # 3. Рухаємося праворуч, доки є правий нащадок
    while current.right is not None:
        current = current.right

    # 4. Повертаємо значення знайденого вузла
    return current.val

# --- Тест ---
if __name__ == "__main__":
    # Створення дерева
    root = TreeNode(20)
    insert(root, 10)
    insert(root, 30)
    insert(root, 40)  # <-- Найбільший елемент
    insert(root, 25)
    insert(root, 5)

    max_val = find_max_value(root)
    print(f"Найбільше значення в дереві: {max_val}") # Очікується 40