from __future__ import annotations


class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


def build_linked_list(values: list[int]) -> ListNode | None:
    dummy = ListNode()
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


def linked_list_to_list(head: ListNode | None) -> list[int]:
    values: list[int] = []

    while head is not None:
        values.append(head.val)
        head = head.next

    return values
