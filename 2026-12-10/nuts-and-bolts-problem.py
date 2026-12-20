# Nuts and Bolts Problem (Medium)
# https://www.geeksforgeeks.org/problems/nuts-and-bolts-problem0431/1

class Solution:
    def matchPairs(self, nuts, bolts):
        order = ['!', '#', '$', '%', '&', '*', '?', '@', '^']
        rank = {character: index for index, character in enumerate(order)}
        nuts.sort(key=lambda character: rank[character])
        bolts.sort(key=lambda character: rank[character])
