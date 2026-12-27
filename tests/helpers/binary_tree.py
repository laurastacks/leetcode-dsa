from __future__ import annotations

from collections import deque


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: TreeNode | None = None,
        right: TreeNode | None = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right


def build_tree(values: list[int | None]) -> TreeNode | None:
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    index = 1

    while queue and index < len(values):
        node = queue.popleft()

        left_value = values[index] if index < len(values) else None
        if left_value is not None:
            node.left = TreeNode(left_value)
            queue.append(node.left)

        index += 1

        right_value = values[index] if index < len(values) else None
        if right_value is not None:
            node.right = TreeNode(right_value)
            queue.append(node.right)

        index += 1

    return root
