# Palindrome Sentence (Easy)
# https://www.geeksforgeeks.org/problems/string-palindromic-ignoring-spaces4723/1
class Solution:
    def isPalinSent(self, s):
        t = [ch.lower() for ch in s if ch.isalnum()]
        return t == t[::-1]
