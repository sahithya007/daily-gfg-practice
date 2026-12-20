# Case Specific Sorting of Strings (Medium)
# https://www.geeksforgeeks.org/problems/case-specific-sorting-of-strings4845/1

class Solution:
    def caseSort(self, s):
        upper = iter(sorted(character for character in s if character.isupper()))
        lower = iter(sorted(character for character in s if character.islower()))
        return ''.join(next(upper) if character.isupper() else next(lower) for character in s)
