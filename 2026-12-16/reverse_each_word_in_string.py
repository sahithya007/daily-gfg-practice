# Reverse Each Word in String (Medium)
# https://www.geeksforgeeks.org/problems/reverse-each-word-in-a-given-string1001/1

class Solution:
    def reverseWords(self, s: str) -> str:
        return ' '.join(word[::-1] for word in s.split())
