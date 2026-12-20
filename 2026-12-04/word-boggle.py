# Word Boggle (Medium)
# https://www.geeksforgeeks.org/problems/word-boggle4143/1
# Solved 2026-12-04 — Python 3

class Solution:
    def wordBoggle(self, board: list[list[str]], dictionary: list[str]) -> list[str]:
        root = {}
        for w in dictionary:
            node = root
            for ch in w:
                node = node.setdefault(ch, {})
            node['#'] = w
        R = len(board)
        C = len(board[0]) if R else 0
        ans = []
        dirs = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        def dfs(i, j, node, visited):
            ch = board[i][j]
            if ch not in node:
                return
            node = node[ch]
            if '#' in node:
                ans.append(node.pop('#'))
            visited.add((i, j))
            for di, dj in dirs:
                ni, nj = i + di, j + dj
                if 0 <= ni < R and 0 <= nj < C and (ni, nj) not in visited:
                    dfs(ni, nj, node, visited)
            visited.remove((i, j))
        for i in range(R):
            for j in range(C):
                if board[i][j] in root:
                    dfs(i, j, root, set())
                if len(ans) == len(dictionary):
                    return ans
        return ans
