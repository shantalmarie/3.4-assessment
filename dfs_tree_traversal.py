# Assessment 3.6: DFS Method in Tree
# Student Name: Shantal Marie Regidor
# Letters used (First Name + Last Name): S, H, A, N, T, A, L, R, E, G, I, D, O, R


class Node:

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def build_level_order_tree(values):
    if not values:
        return None
    nodes = [Node(v) for v in values]
    for i in range(len(nodes)):
        left_index = 2 * i + 1
        right_index = 2 * i + 2
        if left_index < len(nodes):
            nodes[i].left = nodes[left_index]
        if right_index < len(nodes):
            nodes[i].right = nodes[right_index]
    return nodes[0]


def preorder(node, result):
    if node is None:
        return
    result.append(node.value)
    preorder(node.left, result)
    preorder(node.right, result)


def inorder(node, result):
    if node is None:
        return
    inorder(node.left, result)
    result.append(node.value)
    inorder(node.right, result)


def postorder(node, result):
    if node is None:
        return
    postorder(node.left, result)
    postorder(node.right, result)
    result.append(node.value)


if __name__ == "__main__":
    letters = [
        "S",
        "H",
        "A",
        "N",
        "T",
        "A",
        "L",
        "R",
        "E",
        "G",
        "I",
        "D",
        "O",
        "R",
    ]
    root = build_level_order_tree(letters)

    pre_res, in_res, post_res = [], [], []
    preorder(root, pre_res)
    inorder(root, in_res)
    postorder(root, post_res)

    print("PreOrder : " + " -> ".join(pre_res))
    print("InOrder  : " + " -> ".join(in_res))
    print("PostOrder: " + " -> ".join(post_res))