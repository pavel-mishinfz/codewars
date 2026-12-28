from datastructures.linked_lists.LinkedList import LinkedList


def remove_duplicates(llist: LinkedList) -> None:
    seen = set()
    prev_node = None
    curr_node = llist.head
    while curr_node is not None:
        if curr_node.value in seen:
            prev_node.next = curr_node.next
            curr_node = curr_node.next
            continue
        else:
            seen.add(curr_node.value)
        prev_node = curr_node
        curr_node = curr_node.next
