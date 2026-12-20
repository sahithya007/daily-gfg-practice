# Implement Trie (Medium)
# https://www.geeksforgeeks.org/problems/trie-insert-and-search0651/1
# Solved 2026-12-08 — Python 3

class Trie:
    def __init__(self):
        self.children = {}
        self.is_end = False

    def _walk(self, word: str):
        node = self
        for ch in word:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def insert(self, word: str):
        node = self
        for ch in word:
            if ch not in node.children:
                node.children[ch] = Trie()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end

    def isPrefix(self, word: str) -> bool:
        return self._walk(word) is not None
