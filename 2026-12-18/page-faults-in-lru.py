# Page Faults in LRU (Easy)
# https://www.geeksforgeeks.org/problems/page-faults-in-lru5603/1
from collections import OrderedDict


class Solution:
    def pageFaults(self, pages: list[int], c: int) -> int:
        cache = OrderedDict()
        faults = 0
        for page in pages:
            if page in cache:
                cache.move_to_end(page)
            else:
                faults += 1
                if len(cache) >= c:
                    cache.popitem(last=False)
                cache[page] = True
        return faults
