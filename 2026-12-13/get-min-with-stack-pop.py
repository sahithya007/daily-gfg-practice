# Get Min with Stack Pop (Medium)
# https://www.geeksforgeeks.org/problems/get-min-at-pop/1

from collections import deque


def _push(a: list[int], n: int) -> deque:
    stack = deque()
    current_min = None
    for x in a[:n]:
        current_min = x if current_min is None else min(current_min, x)
        stack.append((x, current_min))
    return stack


def _getMinAtPop(stack: deque) -> None:
    while stack:
        top = stack[-1]
        if isinstance(top, tuple):
            print(top[1], end=' ')
            stack.pop()
        else:
            print(min(stack), end=' ')
            stack.pop()
