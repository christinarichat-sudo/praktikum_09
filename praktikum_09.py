from custom_queue import LinkedQueue


class TreeNode:
    """Representasi simpul tunggal pada Binary Tree."""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    """Implementasi Binary Tree Kustom dari Nol."""

    def __init__(self, root_data=None):
        self.root = TreeNode(root_data) if root_data is not None else None

    # ==========================================
    # TUGAS 1: KALKULASI PROPERTI STRUKTURAL
    # ==========================================

    def get_height(self, node):
        """
        Menghitung tinggi pohon berdasarkan jumlah edge.
        Pohon kosong memiliki tinggi -1.
        Pohon hanya root memiliki tinggi 0.
        """
        if node is None:
            return -1

        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)

        return 1 + max(left_height, right_height)

    def count_nodes(self, node):
        """Menghitung jumlah total simpul dalam pohon."""
        if node is None:
            return 0

        return (
            1
            + self.count_nodes(node.left)
            + self.count_nodes(node.right)
        )

    def count_leaves(self, node):
        """Menghitung jumlah simpul daun."""
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 1

        return (
            self.count_leaves(node.left)
            + self.count_leaves(node.right)
        )

    # ==========================================
    # TUGAS 2: DEPTH-FIRST SEARCH (DFS)
    # ==========================================

    def preorder_traversal(self, node, result=None):
        """Penelusuran NLR (Node -> Left -> Right)."""
        if result is None:
            result = []

        if node is not None:
            result.append(node.data)
            self.preorder_traversal(node.left, result)
            self.preorder_traversal(node.right, result)

        return result

    def inorder_traversal(self, node, result=None):
        """Penelusuran LNR (Left -> Node -> Right)."""
        if result is None:
            result = []

        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.data)
            self.inorder_traversal(node.right, result)

        return result

    def postorder_traversal(self, node, result=None):
        """Penelusuran LRN (Left -> Right -> Node)."""
        if result is None:
            result = []

        if node is not None:
            self.postorder_traversal(node.left, result)
            self.postorder_traversal(node.right, result)
            result.append(node.data)

        return result

    # ==========================================
    # TUGAS 3: BREADTH-FIRST SEARCH (BFS)
    # ==========================================

    def level_order_traversal(self):
        """Penelusuran BFS menggunakan LinkedQueue kustom."""
        if self.root is None:
            return []

        result = []
        queue = LinkedQueue()
        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)

            if current.left is not None:
                queue.enqueue(current.left)

            if current.right is not None:
                queue.enqueue(current.right)

        return result


# ==========================================
# FUNGSI REKONSTRUKSI POHON
# ==========================================

def build_tree_from_traversal(preorder_list, inorder_list):
    """Merekonstruksi Binary Tree dari Pre-Order dan In-Order."""

    if not preorder_list or not inorder_list:
        return None

    # Elemen pertama Pre-Order merupakan Root
    root_val = preorder_list[0]
    root = TreeNode(root_val)

    # Menemukan posisi Root pada In-Order
    mid_idx = inorder_list.index(root_val)

    # Membangun Subtree Kiri
    root.left = build_tree_from_traversal(
        preorder_list[1:mid_idx + 1],
        inorder_list[:mid_idx]
    )

    # Membangun Subtree Kanan
    root.right = build_tree_from_traversal(
        preorder_list[mid_idx + 1:],
        inorder_list[mid_idx + 1:]
    )

    return root


# ==========================================
# STUDI KASUS: UKURAN DIREKTORI
# ==========================================

def calculate_total_size(node):
    """Menghitung total ukuran direktori dengan Post-Order."""
    if node is None:
        return 0

    left_size = calculate_total_size(node.left)
    right_size = calculate_total_size(node.right)

    return node.data + left_size + right_size


# ==========================================
# PROGRAM UTAMA
# ==========================================

if __name__ == "__main__":

    # Membangun Binary Tree A, B, C, D, E, F
    tree = BinaryTree('A')

    tree.root.left = TreeNode('B')
    tree.root.right = TreeNode('C')

    tree.root.left.left = TreeNode('D')
    tree.root.left.right = TreeNode('E')

    tree.root.right.right = TreeNode('F')

    # Tugas 1: Properti Struktural
    print("=== PROPERTI STRUKTURAL ===")
    print("Tinggi Pohon:", tree.get_height(tree.root))
    print("Jumlah Simpul:", tree.count_nodes(tree.root))
    print("Jumlah Daun:", tree.count_leaves(tree.root))

    # Tugas 2: DFS Traversal
    print("\n=== DFS TRAVERSAL ===")
    print("Pre-Order:", tree.preorder_traversal(tree.root))
    print("In-Order:", tree.inorder_traversal(tree.root))
    print("Post-Order:", tree.postorder_traversal(tree.root))

    # Tugas 3: BFS Traversal
    print("\n=== BFS TRAVERSAL ===")
    print("Level-Order:", tree.level_order_traversal())

    # Rekonstruksi Pohon
    print("\n=== REKONSTRUKSI POHON ===")

    pre_seq = ['A', 'B', 'D', 'E', 'C', 'F']
    in_seq = ['D', 'B', 'E', 'A', 'C', 'F']

    reconstructed_root = build_tree_from_traversal(
        pre_seq, in_seq
    )

    temp_tree = BinaryTree()
    temp_tree.root = reconstructed_root

    print(
        "Hasil Post-Order Rekonstruksi:",
        temp_tree.postorder_traversal(temp_tree.root)
    )

    # Studi Kasus Ukuran Direktori
    print("\n=== UKURAN DIREKTORI ===")

    root_folder = TreeNode(0)
    root_folder.left = TreeNode(0)   # Dokumen
    root_folder.right = TreeNode(0)  # Media

    root_folder.left.left = TreeNode(2400)   # Skripsi.pdf
    root_folder.left.right = TreeNode(600)   # Laporan.docx
    root_folder.right.left = TreeNode(15000) # Video_Demo.mp4

    total_size = calculate_total_size(root_folder)

    print("Total Ukuran Direktori:", total_size, "KB")