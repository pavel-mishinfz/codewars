from datastructures.linked_lists.LinkedList import LinkedList, Node


def find_kth_from_end(llist: LinkedList, k: int) -> Node:
    """Time: O(N). Auxiliary space: O(1)."""
    curr_node = llist.head
    size = 0
    while curr_node is not None:
        curr_node = curr_node.next
        size += 1

    target_node = llist.head
    for _ in range(size - k):
        target_node = target_node.next

    return target_node

    # use two pointers
    # """Time: O(N). Auxiliary space: O(1)."""
    # p1 = p2 = llist.head
    # for _ in range(k):
    #     p2 = p2.next
    #
    # while p2 is not None:
    #     p1 = p1.next
    #     p2 = p2.next
    #
    # return p1

