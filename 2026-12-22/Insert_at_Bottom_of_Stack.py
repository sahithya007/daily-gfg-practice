# Insert at Bottom of Stack (Easy)
# https://www.geeksforgeeks.org/problems/insert-an-element-at-the-bottom-of-a-stack/1
from typing import List

class Solution:
    def insertAtBottom(self, st: List[int], x: int) -> List[int]:
        return [x] + st
