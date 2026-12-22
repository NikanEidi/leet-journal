# Pattern: Linked List

I reach for this whenever I'm given a chain of nodes instead of an array — each node only knows what comes next, not its position or the whole structure. Mental model: a treasure hunt where each clue only tells you where the next clue is, not how many clues are left. No index, no `len()` — if I want to know anything about the list, I walk it one `.next` at a time.

```python
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
```

On LeetCode, a function takes the `head` (a single `Node`) directly — never a wrapped `LinkedList` container. `LinkedList` classes with `append`/`insert`/`delete` methods are for building a full data structure from scratch; LeetCode problems hand me the chain itself.

## Reverse a Linked List — 2026-12-19

Given `1 -> 2 -> 3 -> None`, return `3 -> 2 -> 1 -> None`. The trick is tracking three things at once while walking the list: `prev` (the node behind), `current` (the node I'm on), and `next_node` (saved before I overwrite `current.next`, or I'd lose the rest of the chain).

```python
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

node1 = Node(1)
node2 = Node(2)
node3 = Node(3)
node1.next = node2
node2.next = node3

head = node1

def rev_ll(head):
    prev = None
    current = head
    while current is not None:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev

head = rev_ll(head)

curr = head
while curr:
    print(curr.value, end=" -> ")
    curr = curr.next
print("None")
```

Ran it, printed `3 -> 2 -> 1 -> None` — correct on the first attempt, no bugs.

## Common mistakes I actually hit

None this time — clean first pass. The key thing that made it click: saving `next_node` *before* reassigning `current.next`, since once I overwrite `current.next` the rest of the original chain is gone if I haven't saved where it was first.

## When I would NOT reach for a linked list

- When I need random access by position (`list[5]`) — arrays/Python lists are O(1) for that, a linked list is O(n) since I'd have to walk from the head every time.
- When memory locality matters for performance — array elements sit contiguous in memory; linked list nodes can be scattered anywhere, which is slower in practice even when the Big-O looks the same.
