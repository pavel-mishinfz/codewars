from datastructures.linked_lists.LinkedList import LinkedList


def remove_duplicates(llist: LinkedList) -> None:
    """Time: O(N^2). Auxiliary space: O(1)."""
    curr_node = llist.head
    while curr_node is not None:
        runner = curr_node
        while runner.next is not None:
            if runner.next.value == curr_node.value:
                runner.next = runner.next.next
            else:
                runner = runner.next
        curr_node = curr_node.next

    # """Time: O(N). Auxiliary space: O(N)."""
    # seen = set()
    # prev_node = None
    # curr_node = llist.head
    # while curr_node is not None:
    #     if curr_node.value in seen:
    #         prev_node.next = curr_node.next
    #         curr_node = curr_node.next
    #         continue
    #     else:
    #         seen.add(curr_node.value)
    #     prev_node = curr_node
    #     curr_node = curr_node.next
